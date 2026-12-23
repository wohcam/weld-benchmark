"""Creates and applies deltas with msdelta.dll, Windows' delta compression API, for bench.py.

    msdelta.py create exe|raw OLD NEW DELTA
    msdelta.py apply OLD DELTA OUT
    msdelta.py version

create and apply print, as JSON, the seconds spent inside CreateDeltaW or ApplyDeltaW. When MSDelta refuses the
inputs with ERROR_INVALID_DATA, as it does above about 32 MB, create writes no delta and prints "refused" instead.
version prints the DLL's path and file version.
"""

import ctypes
import json
import sys
import time
from ctypes import wintypes

ERROR_INVALID_DATA = 13
CALG_CRC32 = 32
# DELTA_FILE_TYPE_SET_RAW_ONLY and DELTA_FILE_TYPE_SET_EXECUTABLES_LATEST from the Windows SDK's msdelta.h.
FILE_TYPE_SETS = {"raw": 0x01, "exe": 0x01 | 0x04 | 0x10 | 0x20 | 0x40 | 0x80}


class DeltaInput(ctypes.Structure):
    _fields_ = [("start", ctypes.c_void_p), ("size", ctypes.c_size_t), ("editable", wintypes.BOOL)]


def load():
    msdelta = ctypes.WinDLL("msdelta.dll", use_last_error=True)
    msdelta.CreateDeltaW.argtypes = [ctypes.c_int64, ctypes.c_int64, ctypes.c_int64, wintypes.LPCWSTR,
                                     wintypes.LPCWSTR, wintypes.LPCWSTR, wintypes.LPCWSTR, DeltaInput,
                                     ctypes.c_void_p, wintypes.UINT, wintypes.LPCWSTR]
    msdelta.CreateDeltaW.restype = wintypes.BOOL
    msdelta.ApplyDeltaW.argtypes = [ctypes.c_int64, wintypes.LPCWSTR, wintypes.LPCWSTR, wintypes.LPCWSTR]
    msdelta.ApplyDeltaW.restype = wintypes.BOOL
    return msdelta


def version(msdelta):
    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    kernel32.GetModuleFileNameW.argtypes = [wintypes.HMODULE, wintypes.LPWSTR, wintypes.DWORD]
    path = ctypes.create_unicode_buffer(32768)
    if not kernel32.GetModuleFileNameW(msdelta._handle, path, len(path)):
        raise ctypes.WinError(ctypes.get_last_error())
    api = ctypes.WinDLL("version", use_last_error=True)
    api.GetFileVersionInfoSizeW.argtypes = [wintypes.LPCWSTR, ctypes.c_void_p]
    api.GetFileVersionInfoW.argtypes = [wintypes.LPCWSTR, wintypes.DWORD, wintypes.DWORD, ctypes.c_void_p]
    api.VerQueryValueW.argtypes = [ctypes.c_void_p, wintypes.LPCWSTR, ctypes.POINTER(ctypes.c_void_p),
                                   ctypes.POINTER(wintypes.UINT)]
    size = api.GetFileVersionInfoSizeW(path.value, None)
    data = ctypes.create_string_buffer(size)
    fixed, length = ctypes.c_void_p(), wintypes.UINT()
    if (not size or not api.GetFileVersionInfoW(path.value, 0, size, data)
            or not api.VerQueryValueW(data, "\\", ctypes.byref(fixed), ctypes.byref(length))):
        raise ctypes.WinError(ctypes.get_last_error())
    # VS_FIXEDFILEINFO: signature, structure version, then the file version's high and low words.
    words = ctypes.cast(fixed, ctypes.POINTER(wintypes.DWORD * 4)).contents
    return {"path": path.value,
            "file_version": f"{words[2] >> 16}.{words[2] & 0xFFFF}.{words[3] >> 16}.{words[3] & 0xFFFF}"}


def main(arguments):
    msdelta = load()
    if arguments == ["version"]:
        print(json.dumps(version(msdelta)))
        return
    if len(arguments) == 5 and arguments[0] == "create" and arguments[1] in FILE_TYPE_SETS:
        old, new, delta = arguments[2:]
        start = time.perf_counter()
        ok = msdelta.CreateDeltaW(FILE_TYPE_SETS[arguments[1]], 0, 0, old, new, None, None, DeltaInput(), None,
                                  CALG_CRC32, delta)
    elif len(arguments) == 4 and arguments[0] == "apply":
        old, delta, out = arguments[1:]
        start = time.perf_counter()
        ok = msdelta.ApplyDeltaW(0, old, delta, out)
    else:
        raise SystemExit(__doc__)
    seconds = time.perf_counter() - start
    if not ok:
        error = ctypes.get_last_error()
        if arguments[0] == "create" and error == ERROR_INVALID_DATA:
            print(json.dumps({"refused": "ERROR_INVALID_DATA"}))
            return
        raise ctypes.WinError(error)
    print(json.dumps({"seconds": seconds}))


if __name__ == "__main__":
    main(sys.argv[1:])
