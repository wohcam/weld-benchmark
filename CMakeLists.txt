cmake_minimum_required(VERSION 4.5)

project(weld_benchmark DESCRIPTION "Benchmarks of weld against other binary diff tools" LANGUAGES CXX)

set(WELD_GIT_REPOSITORY "https://github.com/wohcam/weld.git" CACHE STRING "Repository weld is fetched from")
set(WELD_GIT_TAG "52b100dcc04dd96f5f655a752af19a9a52543f16" CACHE STRING "Commit of weld to build and measure")
option(WELD_BENCHMARK_INTERNAL "Build the benchmarks of weld's internal suffix array and hash" ON)
option(WELD_BENCHMARK_CLANG_TIDY "Run clang-tidy on the benchmarks" OFF)

if(WELD_BENCHMARK_CLANG_TIDY)
	get_filename_component(compiler_dir "${CMAKE_CXX_COMPILER}" DIRECTORY)
	find_program(WELD_BENCHMARK_CLANG_TIDY_EXE NAMES clang-tidy HINTS "${compiler_dir}" REQUIRED)
endif()

function(weld_benchmark_target_defaults target)
	set_target_properties(${target} PROPERTIES CXX_EXTENSIONS OFF COMPILE_WARNING_AS_ERROR ON
		CXX_SCAN_FOR_MODULES OFF)
	if(CMAKE_CXX_COMPILER_FRONTEND_VARIANT STREQUAL "MSVC")
		target_compile_options(${target} PRIVATE /W4 /permissive- /utf-8)
		if(CMAKE_CXX_COMPILER_ID STREQUAL "MSVC")
			target_compile_options(${target} PRIVATE /Zc:__cplusplus /Zc:preprocessor)
		else()
			target_compile_options(${target} PRIVATE -Wconversion -Wsign-conversion -Wshadow
				-Wno-unused-command-line-argument)
		endif()
	else()
		target_compile_options(${target} PRIVATE -Wall -Wextra -Wpedantic -Wconversion -Wsign-conversion -Wshadow)
	endif()
	if(WELD_BENCHMARK_CLANG_TIDY)
		set(tidy "${WELD_BENCHMARK_CLANG_TIDY_EXE}")
		if(CMAKE_CXX_COMPILER_FRONTEND_VARIANT STREQUAL "MSVC")
			# clang-tidy in cl mode turns exceptions off again after the compile command's /EHsc.
			list(APPEND tidy --extra-arg=/EHsc)
		endif()
		set_target_properties(${target} PROPERTIES CXX_CLANG_TIDY "${tidy}")
	endif()
endfunction()

set(CMAKE_RUNTIME_OUTPUT_DIRECTORY "${PROJECT_BINARY_DIR}/bin")

set(WELD_BUILD_TOOL ON)
set(WELD_BUILD_TESTS OFF)
include(FetchContent)
FetchContent_Declare(weld GIT_REPOSITORY "${WELD_GIT_REPOSITORY}" GIT_TAG "${WELD_GIT_TAG}")
FetchContent_MakeAvailable(weld)

add_subdirectory(src)

find_package(Python3 3.12 REQUIRED COMPONENTS Interpreter)
enable_testing()
add_test(NAME harness COMMAND "${Python3_EXECUTABLE}" -m unittest discover -s "${PROJECT_SOURCE_DIR}/harness/tests"
	-t "${PROJECT_SOURCE_DIR}/harness")
set_tests_properties(harness PROPERTIES ENVIRONMENT "WELD_BENCH_BUILD=${PROJECT_BINARY_DIR}")
if(TARGET weld_process_bench)
	set_property(TEST harness APPEND PROPERTY ENVIRONMENT "WELD_BENCH_RUNNER=$<TARGET_FILE:weld_process_bench>")
endif()
