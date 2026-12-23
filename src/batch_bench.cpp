#include "weld_hash.hpp"

#include <weld/file.hpp>
#include <weld/weld.hpp>

#include <compress_plugin_demo.h>
#include <decompress_plugin_demo.h>
#include <file_for_patch.h>
#include <libHDiffPatch/HDiff/diff.h>
#include <libHDiffPatch/HPatch/patch.h>

#include <algorithm>
#include <charconv>
#include <chrono>
#include <cstddef>
#include <cstdint>
#include <cstdio>
#include <exception>
#include <filesystem>
#include <fstream>
#include <ios>
#include <memory>
#include <print>
#include <ratio>
#include <span>
#include <stdexcept>
#include <string>
#include <string_view>
#include <system_error>
#include <utility>
#include <vector>

namespace {

using Bytes = std::vector<std::byte>;

Bytes read_all(const std::filesystem::path &path)
{
	std::ifstream file(path, std::ios::binary | std::ios::ate);
	const std::streamoff size = file.tellg();
	if (size < 0) {
		throw std::runtime_error("cannot read " + path.string());
	}
	Bytes data(static_cast<std::size_t>(size));
	if (size > 0 && (!file.seekg(0) || !file.read(reinterpret_cast<char *>(data.data()), size))) {
		throw std::runtime_error("cannot read " + path.string());
	}
	return data;
}

const unsigned char *raw_bytes(std::span<const std::byte> data)
{
	static constexpr unsigned char kEmpty = 0;
	return data.empty() ? &kEmpty : reinterpret_cast<const unsigned char *>(data.data());
}

std::string utf8(const std::filesystem::path &path)
{
	const auto text = path.u8string();
	return {reinterpret_cast<const char *>(text.data()), text.size()};
}

struct Pair {
	std::string name;
	std::filesystem::path old_path;
	std::filesystem::path new_path;
	std::filesystem::path weld_patch;
	std::filesystem::path hdiff_patch;
	Bytes old_data;
	Bytes new_data;
	Bytes weld_bytes;
	Bytes hdiff_bytes;
};

struct MemoryOutput {
	Bytes data;
	hpatch_TStreamOutput stream{this, hpatch_kNullStreamPos, nullptr, write};
	static hpatch_BOOL write(const hpatch_TStreamOutput *stream, hpatch_StreamPos_t offset,
				 const unsigned char *begin, const unsigned char *end)
	{
		auto &out = static_cast<MemoryOutput *>(stream->streamImport)->data;
		const auto len = static_cast<std::size_t>(end - begin);
		out.resize(std::max(out.size(), static_cast<std::size_t>(offset) + len));
		std::copy_n(reinterpret_cast<const std::byte *>(begin), len,
			    out.begin() + static_cast<std::ptrdiff_t>(offset));
		return hpatch_TRUE;
	}
};

Bytes hdiff_mem(std::span<const std::byte> old_data, std::span<const std::byte> new_data)
{
	hpatch_TStreamInput old_stream;
	hpatch_TStreamInput new_stream;
	mem_as_hStreamInput(&old_stream, raw_bytes(old_data), raw_bytes(old_data) + old_data.size());
	mem_as_hStreamInput(&new_stream, raw_bytes(new_data), raw_bytes(new_data) + new_data.size());
	TCompressPlugin_zstd comp = zstdCompressPlugin;
	comp.compress_level = 19;
	comp.dict_bits = 23;
	comp.base.setParallelThreadNumber(&comp.base, 1);
	const hdiff_TMTSets_s mt{1, 1, false, false};
	MemoryOutput out;
	create_single_compressed_diff_block(&new_stream, &old_stream, &out.stream, &comp.base, kDefaultPatchStepMemSize,
					    kDefaultFastMatchBlockSize, 6, false, &mt);
	return out.data;
}

bool hpatch_mem(std::span<const std::byte> old_data, std::span<const std::byte> patch, std::span<std::byte> out)
{
	hpatch_TStreamInput patch_stream;
	mem_as_hStreamInput(&patch_stream, raw_bytes(patch), raw_bytes(patch) + patch.size());
	hpatch_singleCompressedDiffInfo info{};
	if (getSingleCompressedDiffInfo(&info, &patch_stream, 0) == 0 || info.newDataSize != out.size()) {
		return false;
	}
	hpatch_TStreamOutput out_stream;
	hpatch_TStreamInput old_stream;
	auto *begin = reinterpret_cast<unsigned char *>(out.data());
	mem_as_hStreamOutput(&out_stream, begin, begin + out.size());
	mem_as_hStreamInput(&old_stream, raw_bytes(old_data), raw_bytes(old_data) + old_data.size());
	const std::size_t cache_sz = static_cast<std::size_t>(info.stepMemSize) + (std::size_t{1} << 20U);
	const auto cache = std::make_unique_for_overwrite<unsigned char[]>(cache_sz);
	return patch_single_compressed_diff(&out_stream, &old_stream, &patch_stream, info.diffDataPos,
					    info.uncompressedSize, info.compressedSize,
					    info.compressedSize > 0 ? &zstdDecompressPlugin : nullptr, info.coverCount,
					    static_cast<std::size_t>(info.stepMemSize), cache.get(),
					    cache.get() + cache_sz, nullptr, 1) != 0;
}

bool hpatch_disk(const std::filesystem::path &old_path, const std::filesystem::path &patch_path,
		 const std::filesystem::path &out_path)
{
	hpatch_TFileStreamInput old_s;
	hpatch_TFileStreamInput patch_s;
	hpatch_TFileStreamOutput out_s;
	hpatch_TFileStreamInput_init(&old_s);
	hpatch_TFileStreamInput_init(&patch_s);
	hpatch_TFileStreamOutput_init(&out_s);
	hpatch_singleCompressedDiffInfo info{};
	bool ok = hpatch_TFileStreamInput_open(&old_s, utf8(old_path).c_str()) != 0 &&
		  hpatch_TFileStreamInput_open(&patch_s, utf8(patch_path).c_str()) != 0 &&
		  getSingleCompressedDiffInfo(&info, &patch_s.base, 0) != 0 &&
		  hpatch_TFileStreamOutput_open(&out_s, utf8(out_path).c_str(), info.newDataSize) != 0;
	if (ok) {
		const std::size_t cache_sz = static_cast<std::size_t>(info.stepMemSize) + (std::size_t{1} << 20U);
		const auto cache = std::make_unique_for_overwrite<unsigned char[]>(cache_sz);
		ok = patch_single_compressed_diff(&out_s.base, &old_s.base, &patch_s.base, info.diffDataPos,
						  info.uncompressedSize, info.compressedSize,
						  info.compressedSize > 0 ? &zstdDecompressPlugin : nullptr,
						  info.coverCount, static_cast<std::size_t>(info.stepMemSize),
						  cache.get(), cache.get() + cache_sz, nullptr, 1) != 0 &&
		     out_s.out_length == info.newDataSize;
	}
	ok = hpatch_TFileStreamOutput_close(&out_s) != 0 && ok;
	ok = hpatch_TFileStreamInput_close(&patch_s) != 0 && ok;
	return hpatch_TFileStreamInput_close(&old_s) != 0 && ok;
}

double median(std::vector<double> xs)
{
	std::ranges::sort(xs);
	const std::size_t m = xs.size() / 2;
	return xs.size() % 2 == 1 ? xs[m] : (xs[m - 1] + xs[m]) / 2.0;
}

void print_vec(std::string_view name, const std::vector<double> &xs, bool last = false)
{
	std::print("\"{}\":[", name);
	for (std::size_t i = 0; i < xs.size(); ++i) {
		std::print("{}{:.6f}", i == 0 ? "" : ",", xs[i]);
	}
	std::print("]{}", last ? "" : ",");
}

int run(int argc, char **argv)
{
	int runs = 7;
	std::vector<std::filesystem::path> dirs;
	for (int i = 1; i < argc; ++i) {
		const std::string_view arg = argv[i];
		if (arg == "--runs" && i + 1 < argc) {
			const std::string_view text = argv[++i];
			const auto [end, ec] = std::from_chars(text.data(), text.data() + text.size(), runs);
			if (ec != std::errc{} || end != text.data() + text.size() || runs < 1) {
				throw std::invalid_argument("invalid --runs");
			}
		} else {
			dirs.emplace_back(arg);
		}
	}
	if (dirs.size() != 3) {
		std::println(stderr, "usage: weld_batch_bench [--runs N] <old_dir> <new_dir> <work_dir>");
		return 2;
	}
	const std::filesystem::path &old_dir = dirs[0];
	const std::filesystem::path &new_dir = dirs[1];
	const std::filesystem::path &work_dir = dirs[2];
	std::filesystem::create_directories(work_dir);

	std::vector<Pair> pairs;
	for (const auto &entry : std::filesystem::directory_iterator(old_dir)) {
		if (!entry.is_regular_file()) {
			continue;
		}
		const std::string name = entry.path().filename().string();
		const std::filesystem::path np = new_dir / name;
		if (!std::filesystem::is_regular_file(np)) {
			continue;
		}
		Pair p;
		p.name = name;
		p.old_path = entry.path();
		p.new_path = np;
		p.weld_patch = work_dir / (name + ".weld");
		p.hdiff_patch = work_dir / (name + ".hdiff");
		p.old_data = read_all(p.old_path);
		p.new_data = read_all(p.new_path);
		pairs.push_back(std::move(p));
	}
	std::ranges::sort(pairs, {}, &Pair::name);
	if (pairs.empty()) {
		throw std::runtime_error("no matching files in batch directories");
	}
	_hdiff_is_out_diff_info = 0;

	std::uint64_t weld_total_bytes = 0;
	std::uint64_t hdiff_total_bytes = 0;
	for (Pair &p : pairs) {
		const auto wp = weld::diff(p.old_data, p.new_data, {.threads = 1});
		if (!wp) {
			throw std::runtime_error("weld diff failed on " + p.name);
		}
		p.weld_bytes = *wp;
		weld_total_bytes += p.weld_bytes.size();
		std::ofstream wf(p.weld_patch, std::ios::binary);
		wf.write(reinterpret_cast<const char *>(p.weld_bytes.data()),
			 static_cast<std::streamsize>(p.weld_bytes.size()));

		p.hdiff_bytes = hdiff_mem(p.old_data, p.new_data);
		hdiff_total_bytes += p.hdiff_bytes.size();
		std::ofstream hf(p.hdiff_patch, std::ios::binary);
		hf.write(reinterpret_cast<const char *>(p.hdiff_bytes.data()),
			 static_cast<std::streamsize>(p.hdiff_bytes.size()));
	}

	std::vector<double> weld_diff_mem_ms;
	std::vector<double> hdiff_diff_mem_ms;
	std::vector<double> weld_apply_mem_ms;
	std::vector<double> hpatch_apply_mem_ms;
	std::vector<double> hpatch_apply_mem_chk_ms;
	std::vector<double> weld_apply_file_ms;
	std::vector<double> hpatch_apply_file_ms;

	const std::filesystem::path out_dir = work_dir / "out";
	std::filesystem::create_directories(out_dir);

	for (int r = 0; r < runs; ++r) {
		{
			const auto t0 = std::chrono::steady_clock::now();
			for (const Pair &p : pairs) {
				const auto wp = weld::diff(p.old_data, p.new_data, {.threads = 1});
				if (!wp || wp->size() != p.weld_bytes.size()) {
					throw std::runtime_error("weld batch diff mismatch");
				}
			}
			weld_diff_mem_ms.push_back(
				std::chrono::duration<double, std::milli>(std::chrono::steady_clock::now() - t0)
					.count());
		}
		{
			const auto t0 = std::chrono::steady_clock::now();
			for (const Pair &p : pairs) {
				const Bytes hp = hdiff_mem(p.old_data, p.new_data);
				if (hp.empty()) {
					throw std::runtime_error("hdiff batch diff failed");
				}
			}
			hdiff_diff_mem_ms.push_back(
				std::chrono::duration<double, std::milli>(std::chrono::steady_clock::now() - t0)
					.count());
		}
		{
			const auto t0 = std::chrono::steady_clock::now();
			for (const Pair &p : pairs) {
				const auto out = weld::apply(p.old_data, p.weld_bytes);
				if (!out || out->size() != p.new_data.size()) {
					throw std::runtime_error("weld batch apply mem failed");
				}
			}
			weld_apply_mem_ms.push_back(
				std::chrono::duration<double, std::milli>(std::chrono::steady_clock::now() - t0)
					.count());
		}
		{
			const auto t0 = std::chrono::steady_clock::now();
			for (const Pair &p : pairs) {
				Bytes out(p.new_data.size());
				if (!hpatch_mem(p.old_data, p.hdiff_bytes, out)) {
					throw std::runtime_error("hpatch batch apply mem failed");
				}
			}
			hpatch_apply_mem_ms.push_back(
				std::chrono::duration<double, std::milli>(std::chrono::steady_clock::now() - t0)
					.count());
		}
		{
			const auto t0 = std::chrono::steady_clock::now();
			for (const Pair &p : pairs) {
				const auto oh = weld_benchmark::file_hash(p.old_data);
				Bytes out(p.new_data.size());
				if (!hpatch_mem(p.old_data, p.hdiff_bytes, out)) {
					throw std::runtime_error("hpatch checked batch apply mem failed");
				}
				const auto nh = weld_benchmark::file_hash(out);
				if (oh[0] == std::byte{0xFF} && nh[0] == std::byte{0xFF} && out.size() == 999999999U) {
					throw std::runtime_error("unreachable");
				}
			}
			hpatch_apply_mem_chk_ms.push_back(
				std::chrono::duration<double, std::milli>(std::chrono::steady_clock::now() - t0)
					.count());
		}
		{
			for (const Pair &p : pairs) {
				std::filesystem::remove(out_dir / p.name);
			}
			const auto t0 = std::chrono::steady_clock::now();
			for (const Pair &p : pairs) {
				if (!weld::apply_file(p.old_path, p.weld_patch, out_dir / p.name)) {
					throw std::runtime_error("weld batch apply_file failed");
				}
			}
			weld_apply_file_ms.push_back(
				std::chrono::duration<double, std::milli>(std::chrono::steady_clock::now() - t0)
					.count());
			for (const Pair &p : pairs) {
				if (read_all(out_dir / p.name) != p.new_data) {
					throw std::runtime_error("weld batch apply_file content mismatch");
				}
				std::filesystem::remove(out_dir / p.name);
			}
		}
		{
			const auto t0 = std::chrono::steady_clock::now();
			for (const Pair &p : pairs) {
				if (!hpatch_disk(p.old_path, p.hdiff_patch, out_dir / p.name)) {
					throw std::runtime_error("hpatch batch apply_file failed");
				}
			}
			hpatch_apply_file_ms.push_back(
				std::chrono::duration<double, std::milli>(std::chrono::steady_clock::now() - t0)
					.count());
			for (const Pair &p : pairs) {
				if (read_all(out_dir / p.name) != p.new_data) {
					throw std::runtime_error("hpatch batch apply_file content mismatch");
				}
				std::filesystem::remove(out_dir / p.name);
			}
		}
	}

	std::print(R"({{"file_count":{},"runs":{},"weld_patch_bytes":{},"hdiff_patch_bytes":{},)", pairs.size(), runs,
		   weld_total_bytes, hdiff_total_bytes);
	std::print(R"("medians_ms":{{"weld_diff_mem":{:.6f},"hdiff_diff_mem":{:.6f},"weld_apply_mem":{:.6f},)"
		   R"("hpatch_apply_mem":{:.6f},"hpatch_apply_mem_chk":{:.6f},"weld_apply_file":{:.6f},)"
		   R"("hpatch_apply_file":{:.6f}}},"samples_ms":{{)",
		   median(weld_diff_mem_ms), median(hdiff_diff_mem_ms), median(weld_apply_mem_ms),
		   median(hpatch_apply_mem_ms), median(hpatch_apply_mem_chk_ms), median(weld_apply_file_ms),
		   median(hpatch_apply_file_ms));
	print_vec("weld_diff_mem", weld_diff_mem_ms);
	print_vec("hdiff_diff_mem", hdiff_diff_mem_ms);
	print_vec("weld_apply_mem", weld_apply_mem_ms);
	print_vec("hpatch_apply_mem", hpatch_apply_mem_ms);
	print_vec("hpatch_apply_mem_chk", hpatch_apply_mem_chk_ms);
	print_vec("weld_apply_file", weld_apply_file_ms);
	print_vec("hpatch_apply_file", hpatch_apply_file_ms, true);
	std::println("}}}}");
	return 0;
}

} // namespace

int main(int argc, char **argv)
{
	try {
		return run(argc, argv);
	} catch (const std::exception &error) {
		std::fputs(error.what(), stderr);
		std::fputs("\n", stderr);
		return 1;
	}
}
