find_package(blake3 CONFIG REQUIRED)
find_package(hdiffpatch CONFIG REQUIRED)

add_executable(weld_apply_bench apply_bench.cpp)
target_link_libraries(weld_apply_bench PRIVATE weld::weld BLAKE3::blake3 hdiffpatch::hpatch)
weld_benchmark_target_defaults(weld_apply_bench)

add_executable(weld_diff_bench diff_bench.cpp)
target_link_libraries(weld_diff_bench PRIVATE weld::weld BLAKE3::blake3 hdiffpatch::hdiff)
target_compile_definitions(weld_diff_bench PRIVATE IS_NOTICE_compress_canceled=0)
weld_benchmark_target_defaults(weld_diff_bench)

add_executable(weld_batch_bench batch_bench.cpp)
target_link_libraries(weld_batch_bench PRIVATE weld::weld BLAKE3::blake3 hdiffpatch::hdiff)
target_compile_definitions(weld_batch_bench PRIVATE IS_NOTICE_compress_canceled=0)
weld_benchmark_target_defaults(weld_batch_bench)

if(CMAKE_SYSTEM_NAME STREQUAL "Linux")
	add_executable(weld_process_bench process_bench.cpp)
	target_compile_features(weld_process_bench PRIVATE cxx_std_26)
	weld_benchmark_target_defaults(weld_process_bench)
endif()

if(WELD_BENCHMARK_INTERNAL)
	add_subdirectory(internal)
endif()
