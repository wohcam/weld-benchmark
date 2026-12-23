cmake_minimum_required(VERSION 3.30)
project(hdiffpatch LANGUAGES C CXX)

find_package(zstd CONFIG REQUIRED)
find_package(Threads REQUIRED)

set(definitions
	_IS_NEED_ALL_CompressPlugin=0
	_IS_NEED_DEFAULT_CompressPlugin=0
	_IS_NEED_ALL_ChecksumPlugin=0
	_IS_NEED_DEFAULT_ChecksumPlugin=0
	_IS_NEED_DIR_DIFF_PATCH=0
	_IS_NEED_BSDIFF=0
	_IS_NEED_VCDIFF=0
	_CompressPlugin_zstd
	_IS_USED_MULTITHREAD=1
	ZSTD_MULTITHREAD=1
	_CRT_SECURE_NO_WARNINGS)

set(hpatch_mt libHDiffPatch/HPatch/hpatch_mt)
set(patch_sources
	libHDiffPatch/HPatch/patch.c
	libHDiffPatch/HDiff/private_diff/limit_mem_diff/adler_roll.c
	file_for_patch.c
	${hpatch_mt}/_hcache_old_mt.c
	${hpatch_mt}/_hcache_window_old_mt.c
	${hpatch_mt}/_hinput_mt.c
	${hpatch_mt}/_houtput_mt.c
	${hpatch_mt}/_hpatch_mt.c
	${hpatch_mt}/hpatch_mt.c
	libParallel/parallel_import_c.c)

add_executable(hpatchz hpatchz.c ${patch_sources})
target_compile_definitions(hpatchz PRIVATE ${definitions})
target_link_libraries(hpatchz PRIVATE zstd::libzstd Threads::Threads)

set(diff_dir libHDiffPatch/HDiff)
set(diff_sources
	compress_parallel.cpp
	libParallel/parallel_channel.cpp
	libHDiffPatch/HPatchLite/hpatch_lite.c
	${diff_dir}/diff.cpp
	${diff_dir}/private_diff/match_block.cpp
	${diff_dir}/private_diff/bytes_rle.cpp
	${diff_dir}/private_diff/suffix_string.cpp
	${diff_dir}/private_diff/compress_detect.cpp
	${diff_dir}/private_diff/limit_mem_diff/digest_matcher.cpp
	${diff_dir}/private_diff/limit_mem_diff/stream_serialize.cpp
	${diff_dir}/private_diff/libdivsufsort/divsufsort.cpp
	${diff_dir}/private_diff/libdivsufsort/divsufsort64.cpp
	${diff_dir}/private_diff/window_diff/window_matcher.cpp
	${diff_dir}/private_diff/window_diff/covers_range.cpp)
add_executable(hdiffz hdiffz.cpp hdiffz_import_patch.c ${diff_sources} ${patch_sources})
target_compile_definitions(hdiffz PRIVATE ${definitions})
# zstd's dictionary builder exports divsufsort too; lld-link refuses the duplicate.
set_source_files_properties(
	${diff_dir}/private_diff/libdivsufsort/divsufsort.cpp ${diff_dir}/private_diff/suffix_string.cpp
	TARGET_DIRECTORY hdiffz
	PROPERTIES COMPILE_DEFINITIONS "divsufsort=hdp_divsufsort;divsufsort_version=hdp_divsufsort_version")
target_link_libraries(hdiffz PRIVATE zstd::libzstd Threads::Threads)

install(TARGETS hdiffz hpatchz RUNTIME DESTINATION bin)

# hpatch as a library, for benchmarks that apply in process.
add_library(hpatch STATIC ${patch_sources})
target_compile_definitions(hpatch PUBLIC ${definitions})
target_include_directories(hpatch PUBLIC "$<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}>"
	"$<INSTALL_INTERFACE:include/hdiffpatch>")
target_link_libraries(hpatch PUBLIC zstd::libzstd Threads::Threads)
# Generation stays a benchmark-only dependency, alongside the in-process applier.
add_library(hdiff STATIC ${diff_sources})
target_link_libraries(hdiff PUBLIC hpatch)
set_source_files_properties(
	${diff_dir}/private_diff/libdivsufsort/divsufsort.cpp ${diff_dir}/private_diff/suffix_string.cpp
	TARGET_DIRECTORY hdiff
	PROPERTIES COMPILE_DEFINITIONS "divsufsort=hdp_divsufsort;divsufsort_version=hdp_divsufsort_version")
install(TARGETS hpatch hdiff EXPORT hdiffpatch-targets ARCHIVE DESTINATION lib)
install(FILES decompress_plugin_demo.h compress_plugin_demo.h compress_parallel.h file_for_patch.h
	DESTINATION include/hdiffpatch)
install(FILES ${diff_dir}/diff.h ${diff_dir}/diff_types.h DESTINATION include/hdiffpatch/${diff_dir})
install(FILES libParallel/parallel_import.h libParallel/parallel_import_c.h DESTINATION include/hdiffpatch/libParallel)
install(FILES dirDiffPatch/dir_patch/dir_patch_types.h DESTINATION include/hdiffpatch/dirDiffPatch/dir_patch)
install(FILES libHDiffPatch/HPatch/patch.h libHDiffPatch/HPatch/patch_types.h libHDiffPatch/HPatch/checksum_plugin.h
	DESTINATION include/hdiffpatch/libHDiffPatch/HPatch)
install(FILES ${hpatch_mt}/hpatch_mt.h DESTINATION include/hdiffpatch/${hpatch_mt})
install(EXPORT hdiffpatch-targets NAMESPACE hdiffpatch:: DESTINATION share/hdiffpatch)
file(WRITE "${CMAKE_CURRENT_BINARY_DIR}/hdiffpatch-config.cmake" [[
include(CMakeFindDependencyMacro)
find_dependency(zstd CONFIG)
find_dependency(Threads)
include("${CMAKE_CURRENT_LIST_DIR}/hdiffpatch-targets.cmake")
]])
install(FILES "${CMAKE_CURRENT_BINARY_DIR}/hdiffpatch-config.cmake" DESTINATION share/hdiffpatch)
