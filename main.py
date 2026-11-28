#!/usr/bin/env python3
"""THE GLOBAL DISPATCH — 28 November 2026.

Reads the entry image (entry.png) next to this script, validates it as
a PNG within the competition limits, and writes it to the output
directory unchanged. Deterministic, offline, no clock, no temporary
files.
"""

import os
import struct
import sys
import zlib

VERSION = "the-global-dispatch 1.0.0"

USAGE = """usage: main.py [--check | --self-test | --version | --help]

Validates entry.png (a 1024x1024 PNG, max 1 MiB) and writes it to
$MAKEFUN_OUTPUT_DIR/entry.png, or /output/entry.png by default."""

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576
MAX_DIMENSION = 1024
ENTRY_NAME = "entry.png"


class EntryError(Exception):
    """Raised when the entry image fails validation."""


def script_dir():
    return os.path.dirname(os.path.abspath(__file__))


def entry_path():
    return os.path.join(script_dir(), ENTRY_NAME)


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def output_path():
    return os.path.join(output_dir(), ENTRY_NAME)


def read_entry_bytes():
    path = entry_path()
    try:
        with open(path, "rb") as handle:
            data = handle.read()
    except OSError as exc:
        raise EntryError("cannot read %s: %s" % (path, exc))
    if len(data) > MAX_BYTES:
        raise EntryError(
            "entry.png is %d bytes, over the %d byte limit" % (len(data), MAX_BYTES)
        )
    return data


def validate_png(data):
    """Validate the PNG structure; return (width, height)."""
    if len(data) < 8 or data[:8] != PNG_SIGNATURE:
        raise EntryError("entry.png is not a PNG file (bad signature)")
    offset = 8
    first = True
    last_type = None
    width = height = 0
    while offset + 8 <= len(data):
        length = struct.unpack(">I", data[offset:offset + 4])[0]
        chunk_type = data[offset + 4:offset + 8]
        end = offset + 8 + length + 4
        if end > len(data):
            raise EntryError("truncated chunk %r" % chunk_type)
        chunk_data = data[offset + 8:offset + 8 + length]
        stored_crc = struct.unpack(">I", data[offset + 8 + length:end])[0]
        actual_crc = zlib.crc32(chunk_type + chunk_data) & 0xFFFFFFFF
        if stored_crc != actual_crc:
            raise EntryError("bad CRC in chunk %r" % chunk_type)
        if first:
            if chunk_type != b"IHDR":
                raise EntryError("first chunk is %r, expected IHDR" % chunk_type)
            if length != 13:
                raise EntryError("IHDR has wrong length %d" % length)
            width, height = struct.unpack(">II", chunk_data[:8])
            if width > MAX_DIMENSION or height > MAX_DIMENSION:
                raise EntryError(
                    "image is %dx%d, over the %d px limit"
                    % (width, height, MAX_DIMENSION)
                )
            first = False
        last_type = chunk_type
        offset = end
    if first:
        raise EntryError("no IHDR chunk found")
    if offset != len(data):
        raise EntryError("trailing data after the last chunk")
    if last_type != b"IEND":
        raise EntryError("last chunk is %r, expected IEND" % last_type)
    return width, height


def write_output(data):
    out_dir = output_dir()
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        raise EntryError("cannot create output directory %s: %s" % (out_dir, exc))
    path = output_path()
    try:
        with open(path, "wb") as handle:
            handle.write(data)
        os.chmod(path, 0o644)
    except OSError as exc:
        raise EntryError("cannot write %s: %s" % (path, exc))
    return path


def run():
    data = read_entry_bytes()
    width, height = validate_png(data)
    path = write_output(data)
    return width, height, path


def check():
    data = read_entry_bytes()
    width, height = validate_png(data)
    print("ok: entry.png is a valid PNG (%dx%d, %d bytes)" % (width, height, len(data)))
    return 0


def self_test():
    width, height, first_path = run()
    with open(first_path, "rb") as handle:
        first = handle.read()
    width2, height2, second_path = run()
    with open(second_path, "rb") as handle:
        second = handle.read()
    if first != second or (width, height) != (width2, height2):
        print("self-test failed: outputs differ between runs", file=sys.stderr)
        return 1
    print("self-test passed: two runs byte-identical (%d bytes)" % len(first))
    return 0


def main(argv):
    if "--version" in argv:
        print(VERSION)
        return 0
    if "--help" in argv or "-h" in argv:
        print(USAGE)
        return 0
    if "--self-test" in argv:
        try:
            return self_test()
        except EntryError as exc:
            print("error: %s" % exc, file=sys.stderr)
            return 1
    if "--check" in argv:
        try:
            return check()
        except EntryError as exc:
            print("error: %s" % exc, file=sys.stderr)
            return 1
    if argv:
        print("error: unknown argument(s): %s" % " ".join(argv), file=sys.stderr)
        print(USAGE, file=sys.stderr)
        return 2
    try:
        width, height, path = run()
    except EntryError as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 1
    print("wrote %s (%dx%d, %d bytes)" % (path, width, height, os.path.getsize(path)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
