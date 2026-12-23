#include "weld_hash.hpp"

#include <weld/weld.hpp>

#include <compress_plugin_demo.h>
#include <decompress_plugin_demo.h>
#include <file_for_patch.h>
#include <libHDiffPatch/HDiff/diff.h>

#include <algorithm>
#include <array>
#include <charconv>
#include <chrono>
#include <cstddef>
#include <cstdio>
#include <exception>
#include <filesystem>
#include <fstream>
#include <ios>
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

using Data = std::vector<std::byte>;

Data read_file(const std::filesystem::path &path)
{
	std::ifstream file(path, std::ios::binary | std::ios::ate);
	const std::streamoff size = file.tellg();
	if (size < 0) {
		throw std::runtime_error("cannot read " + path.string());
	}
	Data data(static_cast<std::size_t>(size));
	if (!file.seekg(0) || !file.read(reinterpret_cast<char *>(data.data()), size)) {
		throw std::runtime_error("cannot read " + path.string());
	}
	return data;
}

const unsigned char *bytes(std::span<const std::byte> data)
{
	// Some upstream APIs form begin + size even for an empty input.
	static constexpr unsigned char kEmpty = 0;
	return data.empty() ? &kEmpty : reinterpret_cast<const unsigned char *>(data.data());
}

std::string utf8(const std::filesystem::path &path)
{
	const auto value = path.u8string();
	return {reinterpret_cast<const char *>(value.data()), value.size()};
}

struct FileInput {
	hpatch_TFileStreamInput stream{};
	explicit FileInput(const std::filesystem::path &path)
	{
		hpatch_TFileStreamInput_init(&stream);
		if (hpatch_TFileStreamInput_open(&stream, utf8(path).c_str()) == hpatch_FALSE) {
			throw std::runtime_error("cannot open " + path.string());
		}
	}
	FileInput(const FileInput &) = delete;
	FileInput &operator=(const FileInput &) = delete;
	~FileInput() { hpatch_TFileStreamInput_close(&stream); }
	void close()
	{
		if (hpatch_TFileStreamInput_close(&stream) == hpatch_FALSE) {
			throw std::runtime_error("cannot close hdiff input");
		}
	}
};

struct FileOutput {
	hpatch_TFileStreamOutput stream{};
	explicit FileOutput(const std::filesystem::path &path)
	{
		hpatch_TFileStreamOutput_init(&stream);
		if (hpatch_TFileStreamOutput_open(&stream, utf8(path).c_str(), hpatch_kNullStreamPos) == hpatch_FALSE) {
			throw std::runtime_error("cannot create " + path.string());
		}
		hpatch_TFileStreamOutput_setRandomOut(&stream, hpatch_TRUE);
	}
	FileOutput(const FileOutput &) = delete;
	FileOutput &operator=(const FileOutput &) = delete;
	~FileOutput() { hpatch_TFileStreamOutput_close(&stream); }
	void close()
	{
		if (hpatch_TFileStreamOutput_close(&stream) == hpatch_FALSE) {
			throw std::runtime_error("cannot close hdiff output");
		}
	}
};

struct MemoryOutput {
	Data data;
	hpatch_TStreamOutput stream{this, hpatch_kNullStreamPos, nullptr, write};
	static hpatch_BOOL write(const hpatch_TStreamOutput *stream, hpatch_StreamPos_t offset,
				 const unsigned char *begin, const unsigned char *end)
	{
		auto &data = static_cast<MemoryOutput *>(stream->streamImport)->data;
		const auto length = static_cast<std::size_t>(end - begin);
		if (offset > data.max_size() || length > data.max_size() - static_cast<std::size_t>(offset)) {
			return hpatch_FALSE;
		}
		try {
			data.resize(std::max(data.size(), static_cast<std::size_t>(offset) + length));
			std::copy_n(reinterpret_cast<const std::byte *>(begin), length,
				    data.begin() + static_cast<std::ptrdiff_t>(offset));
			return hpatch_TRUE;
		} catch (...) {
			return hpatch_FALSE;
		}
	}
};

bool check(std::span<const std::byte> old, std::span<const std::byte> newer, std::span<const std::byte> patch)
{
	return check_single_compressed_diff(bytes(newer), bytes(newer) + newer.size(), bytes(old),
					    bytes(old) + old.size(), bytes(patch), bytes(patch) + patch.size(),
					    &zstdDecompressPlugin);
}

// Same block matcher, score, step memory and zstd plugin as -m-6 -SD -c-zstd-19-23. Both library calls include
// their normal patch self-check. All results are also checked outside timing before retaining the sample.
void hdiff(const hpatch_TStreamInput &old, const hpatch_TStreamInput &newer, const hpatch_TStreamOutput &out,
	   int threads)
{
	TCompressPlugin_zstd compressor = zstdCompressPlugin;
	compressor.compress_level = 19;
	compressor.dict_bits = 23;
	compressor.base.setParallelThreadNumber(&compressor.base, threads);
	const hdiff_TMTSets_s settings{static_cast<std::size_t>(threads), static_cast<std::size_t>(threads), false,
				       false};
	create_single_compressed_diff_block(&newer, &old, &out, &compressor.base, kDefaultPatchStepMemSize,
					    kDefaultFastMatchBlockSize, 6, false, &settings);
}

struct Samples {
	std::vector<double> ms;
	std::vector<std::size_t> sizes;
	std::vector<weld::Hash> hashes;
};

struct Outputs {
	std::filesystem::path directory;
	std::filesystem::path patch;
	explicit Outputs(const std::filesystem::path &parent)
	{
		const auto stamp = std::chrono::steady_clock::now().time_since_epoch().count();
		for (unsigned attempt = 0;; ++attempt) {
			directory = parent / ("diff-bench-" + std::to_string(stamp) + "-" + std::to_string(attempt));
			if (std::filesystem::create_directory(directory)) {
				break;
			}
		}
		patch = directory / "patch";
	}
	Outputs(const Outputs &) = delete;
	Outputs &operator=(const Outputs &) = delete;
	~Outputs()
	{
		std::error_code ignored;
		std::filesystem::remove(patch, ignored);
		std::filesystem::remove(directory, ignored);
	}
};

int positive(std::string_view text)
{
	int result = 0;
	const auto parsed = std::from_chars(text.data(), text.data() + text.size(), result);
	if (parsed.ec != std::errc{} || parsed.ptr != text.data() + text.size() || result <= 0) {
		throw std::invalid_argument("expected a positive integer");
	}
	return result;
}

template<class T> void array(std::string_view name, const std::vector<T> &values)
{
	std::print("\"{}\":[", name);
	for (std::size_t i = 0; i < values.size(); ++i) {
		std::print("{}{}", i ? "," : "", values[i]);
	}
	std::print("]");
}

int run(int argc, char **argv)
{
	int runs = 7;
	int threads = 1;
	std::vector<std::filesystem::path> paths;
	for (int i = 1; i < argc; ++i) {
		const std::string_view arg = argv[i];
		if (arg == "--runs" || arg == "--threads") {
			if (++i == argc) {
				throw std::invalid_argument("missing argument");
			}
			(arg == "--runs" ? runs : threads) = positive(argv[i]);
		} else {
			paths.emplace_back(argv[i]);
		}
	}
	if (paths.size() != 3) {
		throw std::invalid_argument(
			"usage: weld_diff_bench [--runs N] [--threads N] <old> <new> <output directory>");
	}
	const Data old = read_file(paths[0]);
	const Data newer = read_file(paths[1]);
	Outputs outputs(paths[2]);
	const std::filesystem::path &destination = outputs.patch;
	weld::DiffOptions options;
	options.threads = threads;
	std::array<Samples, 4> samples;
	constexpr std::array<std::string_view, 4> kNames{"weld_file", "hdiff_file", "weld_memory", "hdiff_memory"};
	_hdiff_is_out_diff_info = 0;
	Data canonical;
	for (int round = 0; round < runs; ++round) {
		for (int member = 0; member < 4; ++member) {
			// Rotate all four operations, reversing alternate rounds.
			const auto index =
				static_cast<std::size_t>((round + (round % 2 != 0 ? 3 - member : member)) % 4);
			auto &sample = samples[index];
			std::filesystem::remove(destination);
			Data patch;
			const auto start = std::chrono::steady_clock::now();
			if (index == 0) {
				if (!weld::diff_file(paths[0], paths[1], destination, options)) {
					throw std::runtime_error("weld file diff failed");
				}
			} else if (index == 1) {
				FileInput old_file(paths[0]);
				FileInput new_file(paths[1]);
				{
					FileOutput output(destination);
					hdiff(old_file.stream.base, new_file.stream.base, output.stream.base, threads);
					output.close();
				}
				FileInput generated(destination);
				if (!check_single_compressed_diff(&new_file.stream.base, &old_file.stream.base,
								  &generated.stream.base, &zstdDecompressPlugin)) {
					throw std::runtime_error("hdiff file self-check failed");
				}
				generated.close();
				new_file.close();
				old_file.close();
			} else if (index == 2) {
				auto result = weld::diff(old, newer, options);
				if (!result) {
					throw std::runtime_error("weld memory diff failed");
				}
				patch = std::move(*result);
			} else {
				hpatch_TStreamInput old_stream;
				hpatch_TStreamInput new_stream;
				mem_as_hStreamInput(&old_stream, bytes(old), bytes(old) + old.size());
				mem_as_hStreamInput(&new_stream, bytes(newer), bytes(newer) + newer.size());
				MemoryOutput output;
				hdiff(old_stream, new_stream, output.stream, threads);
				patch = std::move(output.data);
				if (!check(old, newer, patch)) {
					throw std::runtime_error("hdiff memory self-check failed");
				}
			}
			const auto elapsed =
				std::chrono::duration<double, std::milli>(std::chrono::steady_clock::now() - start)
					.count();
			if (index < 2) {
				patch = read_file(destination);
			}
			if (index % 2 == 0) {
				auto result = weld::apply(old, patch);
				if (!result || *result != newer || (!canonical.empty() && patch != canonical)) {
					throw std::runtime_error(
						"weld diff produced an incorrect or non-deterministic patch");
				}
				canonical = patch;
			} else if (!check(old, newer, patch)) {
				throw std::runtime_error("hdiff diff produced an incorrect patch");
			}
			sample.ms.push_back(elapsed);
			sample.sizes.push_back(patch.size());
			sample.hashes.push_back(weld_benchmark::file_hash(patch));
		}
	}
	std::print(
		R"({{"runs":{},"requested_threads":{},"cache_policy":"warm","self_check_timed":true,"samples_ms":{{)",
		runs, threads);
	for (std::size_t i = 0; i < samples.size(); ++i) {
		if (i != 0) {
			std::print(",");
		}
		array(kNames[i], samples[i].ms);
	}
	std::print("}},\"patch_bytes\":{{");
	for (std::size_t i = 0; i < samples.size(); ++i) {
		if (i != 0) {
			std::print(",");
		}
		array(kNames[i], samples[i].sizes);
	}
	std::print("}},\"patch_hash\":{{");
	for (std::size_t i = 0; i < samples.size(); ++i) {
		std::print("{}\"{}\":[", i != 0 ? "," : "", kNames[i]);
		for (std::size_t j = 0; j < samples[i].hashes.size(); ++j) {
			std::print("{}\"", j != 0 ? "," : "");
			for (std::byte byte : samples[i].hashes[j]) {
				std::print("{:02x}", std::to_integer<unsigned>(byte));
			}
			std::print("\"");
		}
		std::print("]");
	}
	std::println("}}}}");
	return 0;
}

} // namespace

int main(int argc, char **argv)
{
	try {
		return run(argc, argv);
	} catch (const std::invalid_argument &error) {
		std::fputs(error.what(), stderr);
		std::fputs("\n", stderr);
		return 2;
	} catch (const std::exception &error) {
		std::fputs(error.what(), stderr);
		std::fputs("\n", stderr);
		return 1;
	}
}
