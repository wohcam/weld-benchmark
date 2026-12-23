#include "match/suffix_array.hpp"

#include <libsais.h>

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
#include <iterator>
#include <limits>
#include <print>
#include <span>
#include <string_view>
#include <utility>
#include <vector>

namespace {

std::vector<std::byte> read_file(const std::filesystem::path &path)
{
	std::ifstream file(path, std::ios::binary);
	const std::vector<char> chars{std::istreambuf_iterator<char>(file), std::istreambuf_iterator<char>()};
	std::vector<std::byte> bytes(chars.size());
	std::ranges::transform(chars, bytes.begin(), [](char c) { return static_cast<std::byte>(c); });
	return bytes;
}

template<class Run> double best_seconds(int runs, const Run &run)
{
	double best = std::numeric_limits<double>::infinity();
	for (int i = 0; i < runs; ++i) {
		const auto start = std::chrono::steady_clock::now();
		run();
		best = std::min(best, std::chrono::duration<double>(std::chrono::steady_clock::now() - start).count());
	}
	return best;
}

// Usage: weld_sa_bench [--runs N] <file>...  Times the suffix array of each file with weld and with libsais, single-threaded, best of N runs.
int measure(int argc, char **argv)
{
	int runs = 5;
	std::vector<std::filesystem::path> files;
	for (int i = 1; i < argc; ++i) {
		const std::string_view argument = argv[i];
		if (argument == "--runs" && i + 1 < argc) {
			const std::string_view text = argv[++i];
			std::from_chars(text.data(), text.data() + text.size(), runs);
		} else {
			files.emplace_back(argument);
		}
	}
	if (files.empty()) {
		std::println(stderr, "usage: weld_sa_bench [--runs N] <file>...");
		return 2;
	}

	std::println("| file | bytes | weld s | libsais s | weld/libsais |");
	std::println("|---|---:|---:|---:|---:|");
	std::vector<double> ratios;
	for (const std::filesystem::path &path : files) {
		const std::vector<std::byte> text = read_file(path);
		if (text.empty() || text.size() > static_cast<std::size_t>(std::numeric_limits<std::int32_t>::max())) {
			std::println(stderr, "{}: empty or too large for a 32-bit index", path.string());
			return 1;
		}
		std::vector<std::uint32_t> ours(text.size());
		std::vector<std::int32_t> theirs(text.size());
		const double weld_s =
			best_seconds(runs, [&] { weld::detail::build_suffix_array<std::uint32_t>(text, ours); });
		const double libsais_s = best_seconds(runs, [&] {
			libsais(reinterpret_cast<const std::uint8_t *>(text.data()), theirs.data(),
				static_cast<std::int32_t>(text.size()), 0, nullptr);
		});
		if (!std::ranges::equal(ours, theirs,
					[](std::uint32_t a, std::int32_t b) { return std::cmp_equal(a, b); })) {
			std::println(stderr, "{}: the suffix arrays differ", path.string());
			return 1;
		}
		ratios.push_back(weld_s / libsais_s);
		std::println("| {} | {} | {:.3f} | {:.3f} | {:.3f} |", path.filename().string(), text.size(), weld_s,
			     libsais_s, ratios.back());
	}
	std::ranges::sort(ratios);
	const std::size_t half = ratios.size() / 2;
	const double median = ratios.size() % 2 == 1 ? ratios[half] : (ratios[half - 1] + ratios[half]) / 2;
	std::println("\nmedian weld/libsais {:.3f} over {} files, best of {} runs", median, ratios.size(), runs);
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
