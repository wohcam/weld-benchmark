vcpkg_from_github(
	OUT_SOURCE_PATH SOURCE_PATH
	REPO sisong/HDiffPatch
	REF 3b9dca715ca492873bf2c49e22e5d5b7d2a78620
	SHA512 77c938fcb54a696c68218489391b2f74354b71ae478469fe358e57c8952eff22861d5dd073ed74fd6b2564bf99d26d619f27e60269faae7b7b71d79ac4bf8c0d
	HEAD_REF master
)

file(COPY "${CMAKE_CURRENT_LIST_DIR}/CMakeLists.txt" DESTINATION "${SOURCE_PATH}")

vcpkg_cmake_configure(SOURCE_PATH "${SOURCE_PATH}")
vcpkg_cmake_install()
vcpkg_copy_tools(TOOL_NAMES hdiffz hpatchz AUTO_CLEAN)
vcpkg_cmake_config_fixup(CONFIG_PATH share/hdiffpatch)

file(REMOVE_RECURSE "${CURRENT_PACKAGES_DIR}/debug/bin" "${CURRENT_PACKAGES_DIR}/debug/include"
	"${CURRENT_PACKAGES_DIR}/debug/share")
vcpkg_install_copyright(FILE_LIST "${SOURCE_PATH}/LICENSE")
