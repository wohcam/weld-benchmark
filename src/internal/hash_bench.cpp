#include <blake3.h>
#include <xxhash.h>

#include "core/cpu.hpp"
#include "core/hash.hpp"
#include "core/parallel.hpp"

#include <algorithm>
#include <array>
#include <bit>
#include <charconv>
#include <chrono>
#include <cstddef>
#include <cstdint>
#include <cstdio>
#include <cstring>
#include <exception>
#include <print>
#include <span>
#include <string_view>
#include <system_error>
#include <vector>

namespace {

using Digest32 = std::array<std::byte, BLAKE3_OUT_LEN>;
using Digest16 = std::array<std::byte, 16>;

Digest16 xxh3_128(std::span<const std::byte> data) noexcept
{
	XXH128_canonical_t bytes{};
	XXH128_canonicalFromHash(&bytes, XXH3_128bits(data.data(), data.size()));
	Digest16 out{};
	std::memcpy(out.data(), bytes.digest, out.size());
	return out;
}

constexpr std::array<std::byte, sizeof(std::uint64_t)> pack_le64(std::uint64_t value) noexcept
{
	std::array<std::byte, sizeof(std::uint64_t)> out{};
	for (std::size_t i = 0; i < out.size(); ++i) {
		out[i] = static_cast<std::byte>((value >> (8U * i)) & 0xFFU);
	}
	return out;
}

struct MerkleProtos {
	blake3_hasher leaf{};
	blake3_hasher node{};
	blake3_hasher root{};

	MerkleProtos() noexcept
	{
		blake3_hasher_init_derive_key(&leaf, "weld v1 blake3 leaf");
		blake3_hasher_init_derive_key(&node, "weld v1 blake3 node");
		blake3_hasher_init_derive_key(&root, "weld v1 blake3 root");
	}
};

const MerkleProtos &merkle_protos() noexcept
{
	static const MerkleProtos kProtos{};
	return kProtos;
}

Digest32 hash_leaf(std::uint64_t index, std::span<const std::byte> slice) noexcept
{
	blake3_hasher hasher = merkle_protos().leaf;
	const auto prefix = pack_le64(index);
	blake3_hasher_update(&hasher, prefix.data(), prefix.size());
	if (!slice.empty()) {
		blake3_hasher_update(&hasher, slice.data(), slice.size());
	}
	Digest32 out{};
	blake3_hasher_finalize(&hasher, reinterpret_cast<std::uint8_t *>(out.data()), out.size());
	return out;
}

Digest32 hash_node(const Digest32 &left, const Digest32 &right) noexcept
{
	blake3_hasher hasher = merkle_protos().node;
	blake3_hasher_update(&hasher, left.data(), left.size());
	blake3_hasher_update(&hasher, right.data(), right.size());
	Digest32 out{};
	blake3_hasher_finalize(&hasher, reinterpret_cast<std::uint8_t *>(out.data()), out.size());
	return out;
}

Digest32 hash_root(const Digest32 &top, std::uint64_t total_bytes) noexcept
{
	blake3_hasher hasher = merkle_protos().root;
	blake3_hasher_update(&hasher, top.data(), top.size());
	const auto suffix = pack_le64(total_bytes);
	blake3_hasher_update(&hasher, suffix.data(), suffix.size());
	Digest32 out{};
	blake3_hasher_finalize(&hasher, reinterpret_cast<std::uint8_t *>(out.data()), out.size());
	return out;
}

class MerkleStack {
public:
	void push(Digest32 carry) noexcept
	{
		std::size_t depth = 0;
		for (; (mask_ & (std::uint64_t{1} << depth)) != 0; ++depth) {
			carry = hash_node(subtrees_[depth], carry);
			mask_ &= ~(std::uint64_t{1} << depth);
		}
		subtrees_[depth] = carry;
		mask_ |= std::uint64_t{1} << depth;
	}

	Digest32 finish(std::uint64_t total_bytes) const noexcept
	{
		std::uint64_t remaining = mask_;
		const auto first = static_cast<std::size_t>(std::countr_zero(remaining));
		Digest32 acc = subtrees_[first];
		remaining &= remaining - 1U;
		while (remaining != 0) {
			const auto next = static_cast<std::size_t>(std::countr_zero(remaining));
			acc = hash_node(subtrees_[next], acc);
			remaining &= remaining - 1U;
		}
		return hash_root(acc, total_bytes);
	}

private:
	static constexpr std::size_t kMaxDepth = 64;
	std::array<Digest32, kMaxDepth> subtrees_{};
	std::uint64_t mask_ = 0;
};

class Blake3MerkleHasher {
public:
	explicit Blake3MerkleHasher(std::size_t leaf_bytes) noexcept : leaf_bytes_(leaf_bytes) { start_leaf(0); }

	void update(std::span<const std::byte> input) noexcept
	{
		while (!input.empty()) {
			if (leaf_fill_ == leaf_bytes_) {
				stack_.push(finish_leaf());
				++leaf_index_;
				start_leaf(leaf_index_);
			}
			const std::size_t take = std::min(leaf_bytes_ - leaf_fill_, input.size());
			blake3_hasher_update(&leaf_, input.data(), take);
			leaf_fill_ += take;
			total_bytes_ += take;
			input = input.subspan(take);
		}
	}

	Digest32 finalize() noexcept
	{
		const Digest32 tail = finish_leaf();
		if (leaf_index_ == 0) {
			return tail;
		}
		stack_.push(tail);
		return stack_.finish(total_bytes_);
	}

private:
	void start_leaf(std::uint64_t index) noexcept
	{
		leaf_ = merkle_protos().leaf;
		const auto prefix = pack_le64(index);
		blake3_hasher_update(&leaf_, prefix.data(), prefix.size());
		leaf_fill_ = 0;
	}

	Digest32 finish_leaf() noexcept
	{
		Digest32 out{};
		blake3_hasher_finalize(&leaf_, reinterpret_cast<std::uint8_t *>(out.data()), out.size());
		return out;
	}

	std::size_t leaf_bytes_ = 0;
	std::size_t leaf_fill_ = 0;
	std::uint64_t leaf_index_ = 0;
	std::uint64_t total_bytes_ = 0;
	blake3_hasher leaf_{};
	MerkleStack stack_{};
};

bool parse_u64(std::string_view text, std::uint64_t &out) noexcept
{
	const auto [end, err] = std::from_chars(text.data(), text.data() + text.size(), out);
	return err == std::errc{} && end == text.data() + text.size();
}

void fill_deterministic(std::span<std::byte> buf) noexcept
{
	std::uint64_t state = 0x9E3779B97F4A7C15ULL;
	std::size_t pos = 0;
	while (pos + sizeof(state) <= buf.size()) {
		state ^= state >> 12U;
		state ^= state << 25U;
		state ^= state >> 27U;
		const std::uint64_t word = state * 0x2545F4914F6CDD1DULL;
		std::memcpy(buf.data() + pos, &word, sizeof(word));
		pos += sizeof(word);
	}
	for (; pos < buf.size(); ++pos) {
		buf[pos] = static_cast<std::byte>(pos & 0xFFU);
	}
}

Digest32 blake3_256_serial(std::span<const std::byte> data) noexcept
{
	blake3_hasher hasher;
	blake3_hasher_init(&hasher);
	blake3_hasher_update(&hasher, data.data(), data.size());
	Digest32 out{};
	blake3_hasher_finalize(&hasher, reinterpret_cast<std::uint8_t *>(out.data()), out.size());
	return out;
}

Digest16 blake3_128_serial(std::span<const std::byte> data) noexcept
{
	blake3_hasher hasher;
	blake3_hasher_init(&hasher);
	blake3_hasher_update(&hasher, data.data(), data.size());
	Digest16 out{};
	blake3_hasher_finalize(&hasher, reinterpret_cast<std::uint8_t *>(out.data()), out.size());
	return out;
}

Digest32 blake3_256_merkle_stream(std::span<const std::byte> data, std::size_t leaf_bytes,
				  std::size_t step_bytes) noexcept
{
	Blake3MerkleHasher hasher(leaf_bytes);
	std::size_t offset = 0;
	while (offset < data.size()) {
		const std::size_t n = std::min(step_bytes, data.size() - offset);
		hasher.update(data.subspan(offset, n));
		offset += n;
	}
	return hasher.finalize();
}

Digest32 blake3_256_tree(std::span<const std::byte> data, std::size_t leaf_bytes, weld::detail::Workers &workers)
{
	if (data.size() <= leaf_bytes) {
		return hash_leaf(0, data);
	}
	const std::size_t count = (data.size() + leaf_bytes - 1) / leaf_bytes;
	std::vector<Digest32> leaves(count);
	workers.run(count, [&](std::size_t i) {
		const std::size_t offset = i * leaf_bytes;
		const std::size_t len = std::min(leaf_bytes, data.size() - offset);
		leaves[i] = hash_leaf(i, data.subspan(offset, len));
	});
	MerkleStack stack;
	for (const Digest32 &leaf : leaves) {
		stack.push(leaf);
	}
	return stack.finish(data.size());
}

Digest16 xxh3_128_tree(std::span<const std::byte> data, std::size_t leaf_bytes, weld::detail::Workers &workers)
{
	const std::size_t count = data.empty() ? 1 : ((data.size() + leaf_bytes - 1) / leaf_bytes);
	std::vector<Digest16> leaves(count);
	workers.run(count, [&](std::size_t i) {
		const std::size_t offset = i * leaf_bytes;
		const std::size_t len = data.empty() ? 0 : std::min(leaf_bytes, data.size() - offset);
		leaves[i] = xxh3_128(data.subspan(offset, len));
	});
	return xxh3_128({reinterpret_cast<const std::byte *>(leaves.data()), leaves.size() * sizeof(Digest16)});
}

bool verify_merkle_invariants(std::span<const std::byte> sample, unsigned max_threads)
{
	constexpr std::size_t kLeaf = std::size_t{1} << 20;
	blake3_hasher fresh{};
	blake3_hasher_init_derive_key(&fresh, "weld v1 blake3 leaf");
	const auto zero_idx = pack_le64(0);
	blake3_hasher_update(&fresh, zero_idx.data(), zero_idx.size());
	const auto slice = sample.first(std::min<std::size_t>(sample.size(), 1024));
	blake3_hasher_update(&fresh, slice.data(), slice.size());
	Digest32 expected{};
	blake3_hasher_finalize(&fresh, reinterpret_cast<std::uint8_t *>(expected.data()), expected.size());
	if (hash_leaf(0, slice) != expected) {
		return false;
	}

	weld::detail::Workers one(1);
	weld::detail::Workers many(std::max(1U, std::min(max_threads, 4U)));
	constexpr std::array<std::size_t, 6> kCheckSizes = {
		0, 1, std::size_t{64} << 10, kLeaf, kLeaf + 1, (std::size_t{3} * kLeaf) + 37,
	};
	for (const std::size_t n : kCheckSizes) {
		if (n > sample.size()) {
			continue;
		}
		const auto sub = sample.first(n);
		const Digest32 d1 = blake3_256_tree(sub, kLeaf, one);
		const Digest32 dm = blake3_256_tree(sub, kLeaf, many);
		const Digest32 ds_prime = blake3_256_merkle_stream(sub, kLeaf, 4093);
		const Digest32 ds_whole = blake3_256_merkle_stream(sub, kLeaf, std::max<std::size_t>(1, n));
		if (d1 != dm || d1 != ds_prime || d1 != ds_whole) {
			return false;
		}
		if (n <= (kLeaf + 17) && blake3_256_merkle_stream(sub, kLeaf, 1) != d1) {
			return false;
		}
	}
	return true;
}

template<class Fn> double measure_gbps(std::size_t bytes, int rounds, const Fn &fn)
{
	volatile std::uint8_t sink = 0;
	auto warm = fn();
	sink ^= static_cast<std::uint8_t>(warm[0]);
	std::vector<double> samples;
	samples.reserve(static_cast<std::size_t>(rounds));
	for (int r = 0; r < rounds; ++r) {
		const auto t0 = std::chrono::steady_clock::now();
		auto digest = fn();
		const auto t1 = std::chrono::steady_clock::now();
		sink ^= static_cast<std::uint8_t>(digest[0]);
		const double secs = std::chrono::duration<double>(t1 - t0).count();
		samples.push_back((static_cast<double>(bytes) / 1e9) / secs);
	}
	(void)sink;
	std::ranges::sort(samples);
	return samples[samples.size() / 2];
}

int rounds_for(std::size_t bytes) noexcept
{
	if (bytes <= (std::size_t{1} << 20)) {
		return 31;
	}
	if (bytes <= (std::size_t{64} << 20)) {
		return 15;
	}
	if (bytes <= (std::size_t{512} << 20)) {
		return 7;
	}
	return 5;
}

int run_bench(std::span<char *> args)
{
	std::uint64_t max_mib = 2048;
	for (std::size_t i = 1; i + 1 < args.size(); ++i) {
		if (std::string_view(args[i]) == "--max-mib") {
			if (!parse_u64(args[i + 1], max_mib) || max_mib == 0) {
				std::println(stderr, "invalid --max-mib");
				return 2;
			}
			++i;
		}
	}

	const unsigned hw = weld::detail::hardware_threads();
	std::vector<unsigned> thread_list = {1};
	for (const unsigned t : {4U, 8U, 16U, 20U, hw}) {
		if (t > 1 && t <= hw && std::ranges::find(thread_list, t) == thread_list.end()) {
			thread_list.push_back(t);
		}
	}
	std::ranges::sort(thread_list);

	constexpr std::array<std::size_t, 7> kSizes = {
		std::size_t{64} << 10,  std::size_t{1} << 20,    std::size_t{8} << 20,    std::size_t{64} << 20,
		std::size_t{512} << 20, std::size_t{1024} << 20, std::size_t{2048} << 20,
	};

	const std::size_t max_bytes = static_cast<std::size_t>(max_mib) << 20;
	std::size_t largest = 0;
	for (const std::size_t sz : kSizes) {
		if (sz <= max_bytes) {
			largest = sz;
		}
	}
	std::vector<std::byte> storage(std::max<std::size_t>(largest, (std::size_t{3} << 20) + 64));
	fill_deterministic(storage);
	if (!verify_merkle_invariants(storage, hw)) {
		std::println(stderr, "Merkle streaming/parallel invariant check failed");
		return 1;
	}

	const auto &cpu = weld::detail::cpu_features();
	std::println(R"({{"blake3_version":"{}","hardware_threads":{},"cpu_avx2":{},"cpu_bmi2":{},"results":[)",
		     blake3_version(), hw, cpu.avx2, cpu.bmi2);

	weld::detail::Workers one(1);
	bool first_row = true;
	for (const std::size_t sz : kSizes) {
		if (sz > max_bytes) {
			continue;
		}
		const std::span<const std::byte> view(storage.data(), sz);
		const int rounds = rounds_for(sz);

		const Digest16 ref_xxh_tree = xxh3_128_tree(view, std::size_t{1} << 20, one);
		const Digest32 ref_b3_256_1m = blake3_256_tree(view, std::size_t{1} << 20, one);
		const Digest32 ref_b3_256_256k = blake3_256_tree(view, std::size_t{256} << 10, one);
		const Digest32 ref_b3_256_8m = blake3_256_tree(view, std::size_t{8} << 20, one);
		if (blake3_256_merkle_stream(view, std::size_t{1} << 20, std::size_t{64} << 10) != ref_b3_256_1m ||
		    weld::detail::hash_of(view) != ref_b3_256_1m) {
			std::println(stderr, "streaming or library Merkle digest mismatch");
			return 1;
		}

		const double xxh3_1t = measure_gbps(sz, rounds, [&] { return xxh3_128(view); });
		const double b3_256_1t = measure_gbps(sz, rounds, [&] { return blake3_256_serial(view); });
		const double b3_128_1t = measure_gbps(sz, rounds, [&] { return blake3_128_serial(view); });
		const double b3_stream_1t = measure_gbps(sz, rounds, [&] {
			return blake3_256_merkle_stream(view, std::size_t{1} << 20, 1U << 20);
		});

		auto emit = [&](std::string_view algo, unsigned threads, double gbps) {
			std::print("{}\n  {{\"bytes\":{},\"algo\":\"{}\",\"threads\":{},\"gbps\":{:.3f}}}",
				   first_row ? "" : ",", sz, algo, threads, gbps);
			first_row = false;
		};

		emit("xxh3_128_serial", 1, xxh3_1t);
		emit("blake3_256_serial", 1, b3_256_1t);
		emit("blake3_128_serial", 1, b3_128_1t);
		emit("blake3_256_merkle_stream", 1, b3_stream_1t);

		for (const unsigned t : thread_list) {
			weld::detail::Workers pool(t);
			if (xxh3_128_tree(view, std::size_t{1} << 20, pool) != ref_xxh_tree ||
			    blake3_256_tree(view, std::size_t{1} << 20, pool) != ref_b3_256_1m ||
			    blake3_256_tree(view, std::size_t{256} << 10, pool) != ref_b3_256_256k ||
			    blake3_256_tree(view, std::size_t{8} << 20, pool) != ref_b3_256_8m) {
				std::println(stderr, "tree digest mismatch across thread counts");
				return 1;
			}
			emit("xxh3_128_tree_1m", t,
			     measure_gbps(sz, rounds, [&] { return xxh3_128_tree(view, std::size_t{1} << 20, pool); }));
			emit("blake3_256_tree_256k", t, measure_gbps(sz, rounds, [&] {
				     return blake3_256_tree(view, std::size_t{256} << 10, pool);
			     }));
			emit("blake3_256_tree_1m", t, measure_gbps(sz, rounds, [&] {
				     return blake3_256_tree(view, std::size_t{1} << 20, pool);
			     }));
			emit("blake3_256_tree_8m", t, measure_gbps(sz, rounds, [&] {
				     return blake3_256_tree(view, std::size_t{8} << 20, pool);
			     }));
		}
		std::fflush(stdout);
	}
	std::println("\n]}}");
	return 0;
}

} // namespace

int main(int argc, char **argv)
{
	try {
		return run_bench({argv, static_cast<std::size_t>(argc)});
	} catch (const std::exception &error) {
		std::fputs(error.what(), stderr);
		std::fputc('\n', stderr);
		return 1;
	}
}
