#!/usr/bin/env python3
"""THE GLOBAL DISPATCH -- 28 November 2026.

Deterministic entry writer for the Make.fun news-image-20261128 bounty.

Reads the entry image (entry.png) stored next to this script, validates
its PNG structure, and writes the exact bytes to the output directory.
No network, no clock, no temporary files: the same input always
produces the same output bytes.
"""

import os
import struct
import sys
import zlib

VERSION = "1.0.0"
MAX_DIMENSION = 1024
MAX_FILE_SIZE = 1048576
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
OUTPUT_FILENAME = "entry.png"


class EntryError(Exception):
    """Raised when the entry image or the output cannot be used."""


def source_path():
    """Absolute path of entry.png next to this script."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, OUTPUT_FILENAME)


def output_dir():
    """Output directory: $MAKEFUN_OUTPUT_DIR, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def read_source():
    """Read entry.png bytes, or raise EntryError."""
    path = source_path()
    try:
        with open(path, "rb") as handle:
            return handle.read()
    except OSError as exc:
        raise EntryError("cannot read %s: %s" % (path, exc))


def validate_png(data):
    """Validate PNG bytes. Returns (width, height) or raises EntryError."""
    if len(data) > MAX_FILE_SIZE:
        raise EntryError(
            "file too large: %d bytes (limit %d)" % (len(data), MAX_FILE_SIZE)
        )
    if len(data) < 8 or data[:8] != PNG_SIGNATURE:
        raise EntryError("not a PNG file: bad 8-byte signature")
    offset = 8
    seen_ihdr = False
    while offset < len(data):
        if offset + 8 > len(data):
            raise EntryError("truncated chunk header at offset %d" % offset)
        length = struct.unpack(">I", data[offset:offset + 4])[0]
        chunk_type = data[offset + 4:offset + 8]
        body_start = offset + 8
        body_end = body_start + length
        if body_end + 4 > len(data):
            raise EntryError(
                "truncated chunk %r at offset %d" % (chunk_type, offset)
            )
        body = data[body_start:body_end]
        stored_crc = struct.unpack(">I", data[body_end:body_end + 4])[0]
        actual_crc = zlib.crc32(chunk_type)
        actual_crc = zlib.crc32(body, actual_crc)
        if actual_crc != stored_crc:
            raise EntryError("bad CRC in chunk %r" % (chunk_type,))
        if not seen_ihdr:
            if chunk_type != b"IHDR":
                raise EntryError("first chunk is not IHDR")
            if length != 13:
                raise EntryError("IHDR has wrong length %d" % length)
            width, height = struct.unpack(">II", body[:8])
            if width < 1 or height < 1:
                raise EntryError(
                    "IHDR has zero dimension %dx%d" % (width, height)
                )
            if width > MAX_DIMENSION or height > MAX_DIMENSION:
                raise EntryError(
                    "image too large: %dx%d (limit %dx%d)"
                    % (width, height, MAX_DIMENSION, MAX_DIMENSION)
                )
            seen_ihdr = True
        if chunk_type == b"IEND":
            if body_end + 4 != len(data):
                raise EntryError("IEND is not the last chunk")
            return width, height
        offset = body_end + 4
    raise EntryError("missing IEND chunk")


def write_output(data):
    """Write PNG bytes to <output_dir>/entry.png with mode 0644."""
    directory = output_dir()
    try:
        os.makedirs(directory, exist_ok=True)
    except OSError as exc:
        raise EntryError(
            "cannot create output directory %s: %s" % (directory, exc)
        )
    path = os.path.join(directory, OUTPUT_FILENAME)
    try:
        with open(path, "wb") as handle:
            handle.write(data)
        os.chmod(path, 0o644)
    except OSError as exc:
        raise EntryError("cannot write %s: %s" % (path, exc))
    return path


def run_pipeline():
    """Read, validate, write. Returns (path, width, height, size)."""
    data = read_source()
    width, height = validate_png(data)
    path = write_output(data)
    return path, width, height, len(data)


def read_output_bytes(path):
    """Read back the bytes just written, or raise EntryError."""
    try:
        with open(path, "rb") as handle:
            return handle.read()
    except OSError as exc:
        raise EntryError("cannot read back %s: %s" % (path, exc))


def main(argv):
    args = argv[1:]
    if args == ["--version"]:
        print("the-global-dispatch " + VERSION)
        return 0
    if args == ["--check"]:
        try:
            data = read_source()
            width, height = validate_png(data)
        except EntryError as exc:
            print("error: %s" % exc, file=sys.stderr)
            return 1
        print(
            "ok: entry.png is a valid PNG (%dx%d, %d bytes)"
            % (width, height, len(data))
        )
        return 0
    if args == ["--self-test"]:
        try:
            first_path, _, _, _ = run_pipeline()
            first_bytes = read_output_bytes(first_path)
            second_path, _, _, _ = run_pipeline()
            second_bytes = read_output_bytes(second_path)
        except EntryError as exc:
            print("error: %s" % exc, file=sys.stderr)
            return 1
        if first_bytes != second_bytes:
            print(
                "error: self-test failed: two runs differ",
                file=sys.stderr,
            )
            return 1
        print(
            "self-test passed: two runs byte-identical (%d bytes)"
            % len(first_bytes)
        )
        return 0
    if args:
        print("error: unknown argument(s): %s" % " ".join(args), file=sys.stderr)
        print("usage: main.py [--check | --self-test | --version]", file=sys.stderr)
        return 2
    try:
        path, width, height, size = run_pipeline()
    except EntryError as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 1
    print("wrote %s (%dx%d, %d bytes)" % (path, width, height, size))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
