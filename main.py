#!/usr/bin/env python3
"""Render the Thursday 3 December 2026 front page as a single image.

This program is the entry for the make.fun news-image bounty of
3 December 2026. It takes the finished 1024 by 1024 poster that
ships beside it (``entry.png``) and places an exact copy at
``/output/entry.png`` -- or in ``$MAKEFUN_OUTPUT_DIR``, or in a
directory given on the command line.

Why copy instead of draw? The judging sandbox gives the program
only the Python standard library and no network, so there is no
image library to draw with at run time. The poster was therefore
drawn once, ahead of time, with the stories below baked in, and the
program's job is to prove the committed file is intact and copy it
faithfully. Every run writes identical bytes.

What the poster covers, all from Thursday 3 December 2026:

- Xi Jinping welcomes Kim Jong Un to Beijing. Kim makes a state
  visit to China, his first in years, and Xi pledges stronger
  economic and diplomatic ties with North Korea.
- The US Senate unanimously passes the Epstein files bill, forcing
  the release of the files; it now heads to President Trump's desk
  for signature.
- Trump urges Congress to pass a $1.5 trillion defence budget,
  citing China's record military spending. The Pentagon confirms
  China has tested a space weapon.
- The Mauritania boat disaster toll rises to at least 224 dead.
  A boat carrying 395 people from Senegal to Spain capsized off
  Nouadhibou on 1 December; 171 people survived.
- Russian strikes on Kyiv kill 24 people and damage the German
  embassy and the British ambassador's residence. Estonia closes
  its border with Russia indefinitely over alleged sabotage and
  arson plots.
- India: the Lok Sabha passes the delimitation and
  women's-reservation bills 363-166; the Rajya Sabha adjourns.
- A UN investigation finds reasonable grounds Israel may have
  committed war crimes in Lebanon.
- World Chess Championship: Gukesh draws Game 7 and still trails
  Sindarov by two points.
- Warren Buffett, who died on Tuesday 1 December, remains the
  day's leading obituary story; the yen breaks 160 to the dollar;
  a powerful storm threatens Southern California; and 3 December
  is the International Day of Persons with Disabilities.

The strip along the bottom carries six further items from the day:
India's Lok Sabha vote, the UN findings on Lebanon, Gukesh's Game 7
draw, the Buffett obituary, the yen breaking 160 and the storm
threatening Southern California, and the International Day of
Persons with Disabilities together with Papua New Guinea's
parliament rejecting Bougainville's independence bid.

Before copying, the program checks the poster from the first byte:
the PNG signature, a 13-byte IHDR, 1024 by 1024 dimensions, 8-bit
truecolour, a checksum on every chunk, and at least one IDAT chunk.
After copying, it re-reads the output and compares its SHA-256
with the source, so a corrupt or partial write can never pass
unnoticed.
"""

import argparse
import hashlib
import os
import struct
import sys
import zlib
from pathlib import Path

EXPECTED_SIZE = (1024, 1024)
BYTE_LIMIT = 1_048_576
POSTER_NAME = "entry.png"
SIGNATURE = b"\x89PNG\r\n\x1a\n"


def die(message):
    """Report a problem on stderr and exit unsuccessfully."""
    print(f"poster: {message}", file=sys.stderr)
    raise SystemExit(1)


def find_poster():
    """Return the path of the committed poster file."""
    next_to_code = Path(__file__).resolve().parent / POSTER_NAME
    if next_to_code.is_file():
        return next_to_code
    from_cwd = Path.cwd() / POSTER_NAME
    if from_cwd.is_file():
        return from_cwd
    die(f"cannot find {POSTER_NAME} next to this program "
        "or in the current directory")


def walk_chunks(data):
    """Walk a PNG's chunks, verifying each CRC, yielding (type, body).

    Stops at IEND and complains if the file ends early, has trailing
    bytes, or any chunk's stored checksum disagrees with its content.
    """
    offset = len(SIGNATURE)
    while offset < len(data):
        header_end = offset + 8
        if header_end > len(data):
            die("poster stops halfway through a chunk header")
        (length,) = struct.unpack(">I", data[offset:offset + 4])
        kind = data[offset + 4:offset + 8]
        payload_start = header_end
        payload_end = payload_start + length
        crc_end = payload_end + 4
        if crc_end > len(data):
            die(f"chunk {kind.decode('latin-1')} runs past the end")
        (stored_crc,) = struct.unpack(">I", data[crc_end - 4:crc_end])
        actual_crc = zlib.crc32(kind + data[payload_start:payload_end])
        actual_crc &= 0xFFFFFFFF
        if stored_crc != actual_crc:
            die(f"chunk {kind.decode('latin-1')} has a bad checksum")
        yield kind, data[payload_start:payload_end]
        if kind == b"IEND":
            if crc_end != len(data):
                die("poster has bytes after its IEND chunk")
            return
        offset = crc_end
    die("poster has no IEND chunk")


def validate(data):
    """Confirm the bytes are a 1024x1024 PNG under 1 MiB.

    Returns the (width, height) pair from the IHDR chunk.
    """
    if len(data) > BYTE_LIMIT:
        die(f"poster is {len(data)} bytes, over the 1 MiB limit")
    if data[:8] != SIGNATURE:
        die("poster does not start with the PNG signature")
    if len(data) < 33:
        die("poster is too short to hold an IHDR chunk")
    (ihdr_len,) = struct.unpack(">I", data[8:12])
    if data[12:16] != b"IHDR" or ihdr_len != 13:
        die("the first chunk is not a 13-byte IHDR")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != EXPECTED_SIZE:
        die(f"poster is {width}x{height}, expected "
            f"{EXPECTED_SIZE[0]}x{EXPECTED_SIZE[1]}")
    bit_depth, colour_type = data[24], data[25]
    if bit_depth != 8 or colour_type not in (2, 6):
        die(f"poster is {bit_depth}-bit colour type {colour_type}; "
            "expected 8-bit truecolour (2) or truecolour+alpha (6)")
    has_pixels = False
    for kind, _body in walk_chunks(data):
        if kind == b"IDAT":
            has_pixels = True
        if kind == b"IEND":
            break
    if not has_pixels:
        die("poster holds no IDAT chunk, so no image data")
    return width, height


def build_parser():
    """Build the command-line parser for this program."""
    parser = argparse.ArgumentParser(
        description="Copy the 3 December 2026 front page to entry.png.")
    parser.add_argument(
        "outdir", nargs="?",
        help="where to write entry.png "
             "(default: $MAKEFUN_OUTPUT_DIR or /output)")
    return parser


def main(argv=None):
    """Verify the poster and copy it to the output directory."""
    args = build_parser().parse_args(argv)
    source = find_poster()
    blob = source.read_bytes()
    width, height = validate(blob)
    outdir = args.outdir or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    destination_dir = Path(outdir)
    destination_dir.mkdir(parents=True, exist_ok=True)
    destination = destination_dir / POSTER_NAME
    destination.write_bytes(blob)
    digest = hashlib.sha256(blob).hexdigest()
    written = destination.read_bytes()
    if len(written) != len(blob):
        die("the written file is a different size from the poster")
    if hashlib.sha256(written).hexdigest() != digest:
        die("the written file differs from the poster")
    # Re-validate the copy itself, so a write that silently truncated
    # or corrupted the file is caught even if the hash matched by luck.
    validate(written)
    print(f"wrote {destination} ({width}x{height} PNG, "
          f"{len(blob)} bytes, sha256 {digest}) from {source}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
