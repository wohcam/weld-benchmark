#include "weld_hash.hpp"

#include <weld/file.hpp>
#include <weld/weld.hpp>

extern "C" {
#include <decompress_plugin_demo.h>
#include <file_for_patch.h>
#include <libHDiffPatch/HPatch/patch.h>
}

#include <algorithm>
#include <charconv>
#include <chrono>
#include <cstddef>
#include <cstdio>
#include <exception>
#include <expected>
#include <filesystem>
#include <fstream>
#include <ios>
#include <memory>
#include <optional>
#include <print>
#include <ratio>
#include <stdexcept>
#include <span>
#include <string>
#include <string_view>
#include <system_error>
#include <vector>

namespace {

// Whether data hashes to what the patch states, as far as it states it.
bool matches(const weld::PatchInfo &info, const weld::Hash &stated, std::span<const std::byte> data)
{
	const weld::Hash computed = weld_benchmark::file_hash(data);
	return std::equal(stated.begin(), stated.begin() + info.hash_size, computed.begin());
}

std::vector<std::byte> read_file(const std::filesystem::path &path)
{
	std::ifstream file(path, std::ios::binary | std::ios::ate);
	const std::streamoff size = file.tellg();
	if (size < 0) {
		throw std::runtime_error("cannot read " + path.string());
	}
	std::vector<std::byte> bytes(static_cast<std::size_t>(size));
	if (!file.seekg(0) || !file.read(reinterpret_cast<char *>(bytes.data()), size)) {
		throw std::runtime_error("cannot read " + path.string());
	}
	return bytes;
}

// Each invocation owns a directory, so concurrent benches cannot remove each other's output or an existing file.
struct Outputs {

	std::filesystem::path directory;
	std::filesystem::path weld;
	std::filesystem::path hpatch;

	explicit Outputs(const std::filesystem::path &parent)
	{
		const auto stamp = std::chrono::steady_clock::now().time_since_epoch().count();
		for (unsigned attempt = 0;; ++attempt) {
			directory = parent / ("apply-bench-" + std::to_string(stamp) + "-" + std::to_string(attempt));
			if (std::filesystem::create_directory(directory)) {
				break;
			}
		}
		weld = directory / "weld.out";
		hpatch = directory / "hpatch.out";
	}
	Outputs(const Outputs &) = delete;
	Outputs &operator=(const Outputs &) = delete;
	~Outputs()
	{
		std::error_code ignored;
		std::filesystem::remove(weld, ignored);
		std::filesystem::remove(hpatch, ignored);
		std::filesystem::remove(directory, ignored);
	}
};

const unsigned char *bytes(std::span<const std::byte> data)
{
	return reinterpret_cast<const unsigned char *>(data.data());
}

std::string utf8(const std::filesystem::path &path)
{
	const std::u8string text = path.u8string();
	return {reinterpret_cast<const char *>(text.data()), text.size()};
}

// hpatch with hpatchz's default 8 MiB cache, taken from malloc without clearing.
bool hpatch(const hpatch_TStreamOutput *out, const hpatch_TStreamInput *old_stream, const hpatch_TStreamInput *patch,
	    const hpatch_singleCompressedDiffInfo &info, int threads)
{
	const std::size_t cache_size = static_cast<std::size_t>(info.stepMemSize) + (std::size_t{1} << 23);
	const std::unique_ptr<unsigned char[]> cache = std::make_unique_for_overwrite<unsigned char[]>(cache_size);
	return patch_single_compressed_diff(out, old_stream, patch, info.diffDataPos, info.uncompressedSize,
					    info.compressedSize,
					    info.compressedSize > 0 ? &zstdDecompressPlugin : nullptr, info.coverCount,
					    static_cast<std::size_t>(info.stepMemSize), cache.get(),
					    cache.get() + cache_size, nullptr, static_cast<std::size_t>(threads)) != 0;
}

bool hpatch_memory(std::span<const std::byte> old_data, std::span<const std::byte> patch, std::span<std::byte> out,
		   int threads)
{
	hpatch_TStreamInput patch_stream;
	mem_as_hStreamInput(&patch_stream, bytes(patch), bytes(patch) + patch.size());
	hpatch_singleCompressedDiffInfo info{};
	if (getSingleCompressedDiffInfo(&info, &patch_stream, 0) == 0 || info.newDataSize != out.size()) {
		return false;
	}
	hpatch_TStreamOutput out_stream;
	hpatch_TStreamInput old_stream;
	auto *out_begin = reinterpret_cast<unsigned char *>(out.data());
	mem_as_hStreamOutput(&out_stream, out_begin, out_begin + out.size());
	mem_as_hStreamInput(&old_stream, bytes(old_data), bytes(old_data) + old_data.size());
	return hpatch(&out_stream, &old_stream, &patch_stream, info, threads);
}

// hpatch from file to file through hpatchz's own file streams.
bool hpatch_file(const std::filesystem::path &old_path, const std::filesystem::path &patch_path,
		 const std::filesystem::path &out_path, int threads)
{
	hpatch_TFileStreamInput old_stream;
	hpatch_TFileStreamInput patch_stream;
	hpatch_TFileStreamOutput out_stream;
	hpatch_TFileStreamInput_init(&old_stream);
	hpatch_TFileStreamInput_init(&patch_stream);
	hpatch_TFileStreamOutput_init(&out_stream);
	hpatch_singleCompressedDiffInfo info{};
	bool done = hpatch_TFileStreamInput_open(&old_stream, utf8(old_path).c_str()) != 0 &&
		    hpatch_TFileStreamInput_open(&patch_stream, utf8(patch_path).c_str()) != 0 &&
		    getSingleCompressedDiffInfo(&info, &patch_stream.base, 0) != 0 &&
		    hpatch_TFileStreamOutput_open(&out_stream, utf8(out_path).c_str(), info.newDataSize) != 0 &&
		    hpatch(&out_stream.base, &old_stream.base, &patch_stream.base, info, threads) &&
		    out_stream.out_length == info.newDataSize;
	done = hpatch_TFileStreamOutput_close(&out_stream) != 0 && done;
	done = hpatch_TFileStreamInput_close(&patch_stream) != 0 && done;
	return hpatch_TFileStreamInput_close(&old_stream) != 0 && done;
}

struct Times {
	std::vector<double> ms;

	double best() const { return std::ranges::min(ms); }
	double median() const
	{
		std::vector<double> sorted = ms;
		std::ranges::sort(sorted);
		const std::size_t half = sorted.size() / 2;
		return sorted.size() % 2 == 1 ? sorted[half] : (sorted[half - 1] + sorted[half]) / 2;
	}
};

template<class Run> void time(Times &times, const Run &run)
{
	const auto start = std::chrono::steady_clock::now();
	run();
	times.ms.push_back(std::chrono::duration<double, std::milli>(std::chrono::steady_clock::now() - start).count());
}

void print_samples(std::string_view name, const Times &times, bool last = false)
{
	std::print("\"{}\": [", name);
	for (std::size_t i = 0; i < times.ms.size(); ++i) {
		std::print("{}{:.6f}", i == 0 ? "" : ", ", times.ms[i]);
	}
	std::print("]{}", last ? "" : ", ");
}

// Usage: weld_apply_bench [--runs N] <old> <new> <weld patch> <hdiffz patch>
// Applies in process N times each, in turn: weld::apply_file and hpatch through hpatchz's file streams (old, patch and
// new on disk, the new file a new one each run), weld::apply on spans and hpatch from memory into a new buffer, and the
// two BLAKE3 hashes weld checks, which hpatch does not compute. Each run's output is checked, and removed or freed,
// outside its time. Prints one JSON object of the best and median milliseconds.
int measure(int argc, char **argv)
{
	int runs = 21;
	int hpatch_threads = 1;
	std::vector<std::filesystem::path> paths;
	for (int i = 1; i < argc; ++i) {
		const std::string_view argument = argv[i];
		if ((argument == "--runs" || argument == "--hpatch-threads") && i + 1 < argc) {
			int &value = argument == "--runs" ? runs : hpatch_threads;
			const std::string_view text = argv[++i];
			const auto parsed = std::from_chars(text.data(), text.data() + text.size(), value);
			if (parsed.ec != std::errc{} || parsed.ptr != text.data() + text.size()) {
				value = 0;
			}
		} else {
			paths.emplace_back(argument);
		}
	}
	if (paths.size() != 4 || runs < 1 || hpatch_threads < 1 || hpatch_threads > 5) {
		std::println(
			stderr,
			"usage: weld_apply_bench [--runs N] [--hpatch-threads 1..5] <old> <new> <weld patch> <hdiffz patch>");
		return 2;
	}
	const std::filesystem::path &old_path = paths[0];
	const std::filesystem::path &weld_path = paths[2];
	const std::filesystem::path &hdiff_path = paths[3];
	const std::vector<std::byte> old_data = read_file(old_path);
	const std::vector<std::byte> new_data = read_file(paths[1]);
	const std::vector<std::byte> weld_patch = read_file(weld_path);
	const std::vector<std::byte> hdiff_patch = read_file(hdiff_path);
	const Outputs outputs(weld_path.parent_path().empty() ? "." : weld_path.parent_path());
	const std::filesystem::path &out_path = outputs.weld;
	const std::filesystem::path &hpatch_out_path = outputs.hpatch;
	const auto info = weld::inspect(weld_patch);
	if (!info) {
		std::println(stderr, "{}: {}", weld_path.string(), info.error().detail);
		return 1;
	}

	Times file;
	Times hpatch_files;
	Times memory;
	Times hpatch_memories;
	Times hashes;
	Times checked_files;
	Times checked_memories;
	bool same = true;
	for (int run = 0; run < runs; ++run) {
		// Rotate file, memory and hash groups; rotate and reverse the three implementations within each group.
		// Check and free every result before the next operation, outside timing.
		for (int group = 0; group < 3; ++group) {
			const int operation = (group + run) % 3;
			if (operation == 2) {
				time(hashes, [&] {
					const bool old_hash = matches(*info, info->old_hash, old_data);
					same = matches(*info, info->new_hash, new_data) && old_hash && same;
				});
				continue;
			}
			for (int member = 0; member < 3; ++member) {
				const int implementation = (run + (run % 2 == 0 ? member : 2 - member)) % 3;
				const bool competitor = implementation != 0;
				const bool checked = implementation == 2;
				if (operation == 0) {
					const std::filesystem::path &output = competitor ? hpatch_out_path : out_path;
					Times &hpatch_times = checked ? checked_files : hpatch_files;
					Times &times = competitor ? hpatch_times : file;
					time(times, [&] {
						if (checked) {
							same = matches(*info, info->old_hash, read_file(old_path)) &&
							       same;
						}
						same = (competitor ? hpatch_file(old_path, hdiff_path, output,
										 hpatch_threads)
								   : static_cast<bool>(weld::apply_file(
									     old_path, weld_path, output))) &&
						       same;
						if (checked) {
							same = matches(*info, info->new_hash, read_file(output)) &&
							       same;
						}
					});
					same = read_file(output) == new_data && same;
					std::filesystem::remove(output);
				} else if (!competitor) {
					std::optional<std::expected<std::vector<std::byte>, weld::Error>> applied;
					time(memory, [&] { applied.emplace(weld::apply(old_data, weld_patch)); });
					same = applied.has_value() && *applied && **applied == new_data && same;
				} else {
					std::unique_ptr<std::byte[]> out;
					time(checked ? checked_memories : hpatch_memories, [&] {
						if (checked) {
							same = matches(*info, info->old_hash, old_data) && same;
						}
						out = std::make_unique_for_overwrite<std::byte[]>(new_data.size());
						const std::span<std::byte> data(out.get(), new_data.size());
						same = hpatch_memory(old_data, hdiff_patch, data, hpatch_threads) &&
						       same;
						if (checked) {
							same = matches(*info, info->new_hash, data) && same;
						}
					});
					same = std::ranges::equal(std::span(out.get(), new_data.size()), new_data) &&
					       same;
				}
			}
		}
		if (!same) {
			std::println(stderr, "an apply failed or did not rebuild the new file in round {}", run);
			return 1;
		}
	}
	if (!same) {
		std::println(stderr, "an apply failed or did not rebuild the new file");
		return 1;
	}
	std::print(
		R"({{"runs": {}, "hpatch_requested_threads": {}, "weld_file_ms": [{:.6f}, {:.6f}], "hpatch_file_ms": [{:.6f}, {:.6f}], )"
		R"("weld_memory_ms": [{:.3f}, {:.3f}], "hpatch_memory_ms": [{:.3f}, {:.3f}], )"
		R"("hashes_ms": [{:.6f}, {:.6f}], )"
		R"("hpatch_file_checked_ms": [{:.6f}, {:.6f}], "hpatch_memory_checked_ms": [{:.6f}, {:.6f}], )"
		R"("cache_policy": "warm", "order": "rotating groups; rotating and reversed triples", "samples_ms": {{)",
		runs, hpatch_threads, file.best(), file.median(), hpatch_files.best(), hpatch_files.median(),
		memory.best(), memory.median(), hpatch_memories.best(), hpatch_memories.median(), hashes.best(),
		hashes.median(), checked_files.best(), checked_files.median(), checked_memories.best(),
		checked_memories.median());
	print_samples("weld_file", file);
	print_samples("hpatch_file", hpatch_files);
	print_samples("weld_memory", memory);
	print_samples("hpatch_memory", hpatch_memories);
	print_samples("hashes", hashes);
	print_samples("hpatch_file_checked", checked_files);
	print_samples("hpatch_memory_checked", checked_memories, true);
	std::println("}}}}");
	return 0;
}

} // namespace

int main(int argc, char **argv)
{
	try {
		return measure(argc, argv);
	} catch (const std::exception &error) {
		std::fputs(error.what(), stderr);
		std::fputs("\n", stderr);
		return 1;
	}
}
