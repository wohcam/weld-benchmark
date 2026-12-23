find_package(blake3 CONFIG REQUIRED)
find_package(libsais CONFIG REQUIRED)
find_package(xxHash CONFIG REQUIRED)

add_executable(weld_hash_bench hash_bench.cpp)
target_include_directories(weld_hash_bench PRIVATE "${weld_SOURCE_DIR}/src")
target_link_libraries(weld_hash_bench PRIVATE weld::weld BLAKE3::blake3 xxHash::xxhash)
weld_benchmark_target_defaults(weld_hash_bench)

add_executable(weld_sa_bench sa_bench.cpp)
target_include_directories(weld_sa_bench PRIVATE "${weld_SOURCE_DIR}/src")
target_link_libraries(weld_sa_bench PRIVATE weld::weld libsais)
weld_benchmark_target_defaults(weld_sa_bench)
