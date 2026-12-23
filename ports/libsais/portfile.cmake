vcpkg_from_github(
	OUT_SOURCE_PATH SOURCE_PATH
	REPO IlyaGrebnov/libsais
	REF v2.12.3
	SHA512 da0e9e51904a66c73ae4c362610cd9c55aa6f4db66189492e85205074d2413fd6066c7520cf4d78b4ade5ef0f0f12d8e44007bec9e377c94e9fd15d7f74bb91a
	HEAD_REF master
)

vcpkg_cmake_configure(SOURCE_PATH "${SOURCE_PATH}" OPTIONS -DLIBSAIS_USE_OPENMP=OFF -DLIBSAIS_BUILD_SHARED_LIB=OFF)
vcpkg_cmake_install()
vcpkg_cmake_config_fixup(CONFIG_PATH lib/cmake/libsais)

file(REMOVE_RECURSE "${CURRENT_PACKAGES_DIR}/debug/include")
vcpkg_install_copyright(FILE_LIST "${SOURCE_PATH}/LICENSE")
