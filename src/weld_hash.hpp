#pragma once

#include <weld/patch.hpp>

#include <blake3.h>

#include <algorithm>
#include <array>
#include <bit>
#include <cstddef>
#include <cstdint>
#include <span>

namespace weld_benchmark {

inline constexpr std::size_t kLeafSize = std::size_t{1} << 20;

struct HashKeys {
	blake3_hasher leaf{};
	blake3_hasher node{};
	blake3_hasher root{};

	HashKeys() noexcept
	{
		blake3_hasher_init_derive_key(&leaf, "weld v1 blake3 leaf");
		blake3_hasher_init_derive_key(&node, "weld v1 blake3 node");
		blake3_hasher_init_derive_key(&root, "weld v1 blake3 root");
	}
};

inline const HashKeys &hash_keys() noexcept
{
	static const HashKeys kKeys;
	return kKeys;
}

inline void update_le64(blake3_hasher &hasher, std::uint64_t value) noexcept
{
	std::array<std::byte, 8> bytes{};
	for (std::size_t i = 0; i < bytes.size(); ++i) {
		bytes[i] = static_cast<std::byte>(value >> (8 * i));
	}
	blake3_hasher_update(&hasher, bytes.data(), bytes.size());
}

inline weld::Hash finish(const blake3_hasher &hasher) noexcept
{
	weld::Hash out{};
	blake3_hasher_finalize(&hasher, reinterpret_cast<std::uint8_t *>(out.data()), out.size());
	return out;
}

inline weld::Hash node(const weld::Hash &left, const weld::Hash &right) noexcept
{
	blake3_hasher hasher = hash_keys().node;
	blake3_hasher_update(&hasher, left.data(), left.size());
	blake3_hasher_update(&hasher, right.data(), right.size());
	return finish(hasher);
}

// The hash weld states for a file, on the calling thread: each 1 MiB leaf is hashed under the leaf key with its index,
// leaves are paired under the node key as a binary counter would carry, and the top is hashed under the root key with
// the file's size. A file of at most one leaf hashes to its leaf.
inline weld::Hash file_hash(std::span<const std::byte> data) noexcept
{
	std::array<weld::Hash, 64> subtrees{};
	std::uint64_t mask = 0;
	const std::size_t leaves = std::max<std::size_t>(1, (data.size() + kLeafSize - 1) / kLeafSize);
	for (std::size_t i = 0; i < leaves; ++i) {
		const std::span<const std::byte> leaf =
			data.subspan(i * kLeafSize).first(std::min(kLeafSize, data.size() - (i * kLeafSize)));
		blake3_hasher hasher = hash_keys().leaf;
		update_le64(hasher, i);
		blake3_hasher_update(&hasher, leaf.data(), leaf.size());
		weld::Hash carry = finish(hasher);
		std::size_t depth = 0;
		for (; (mask & (std::uint64_t{1} << depth)) != 0; ++depth) {
			carry = node(subtrees[depth], carry);
			mask &= ~(std::uint64_t{1} << depth);
		}
		subtrees[depth] = carry;
		mask |= std::uint64_t{1} << depth;
	}
	if (leaves == 1) {
		return subtrees[0];
	}
	weld::Hash top = subtrees[static_cast<std::size_t>(std::countr_zero(mask))];
	for (mask &= mask - 1; mask != 0; mask &= mask - 1) {
		top = node(subtrees[static_cast<std::size_t>(std::countr_zero(mask))], top);
	}
	blake3_hasher hasher = hash_keys().root;
	blake3_hasher_update(&hasher, top.data(), top.size());
	update_le64(hasher, data.size());
	return finish(hasher);
}

} // namespace weld_benchmark
