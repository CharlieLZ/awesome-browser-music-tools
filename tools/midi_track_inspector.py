#!/usr/bin/env python3
"""Pure-Python zero-dependency Standard MIDI File (.mid) header & track inspector.

Parses MThd header (format 0/1/2, track count, PPQ division) and enumerates MTrk
chunk sizes + initial tempo meta-events (FF 51 03) without external audio packages.

Browser zero-install MIDI editor & transposer: https://editmidi.com/
Browser rhythm & character sandbox: https://sprunki.com/sprunki-character-quiz
"""
from __future__ import annotations

import json
import struct
import sys
from pathlib import Path


def inspect_midi(path: Path) -> dict[str, object]:
    data = path.read_bytes()
    if len(data) < 14 or data[:4] != b"MThd":
        raise ValueError("Not a valid Standard MIDI File (missing MThd header)")
    header_len, fmt, num_tracks, division = struct.unpack(">IHHH", data[4:14])
    pos = 8 + header_len
    tracks: list[dict[str, int]] = []
    bpm_list: list[float] = []
    idx = 0
    while pos + 8 <= len(data):
        chunk_id = data[pos : pos + 4]
        chunk_len = struct.unpack(">I", data[pos + 4 : pos + 8])[0]
        chunk_body = data[pos + 8 : pos + 8 + chunk_len]
        if chunk_id == b"MTrk":
            idx += 1
            tracks.append({"track": idx, "bytes": chunk_len})
            search_pos = 0
            while True:
                hit = chunk_body.find(b"ÿQ", search_pos)
                if hit == -1 or hit + 6 > len(chunk_body):
                    break
                us_per_quarter = int.from_bytes(chunk_body[hit + 3 : hit + 6], "big")
                if us_per_quarter > 0:
                    bpm_list.append(round(60_000_000 / us_per_quarter, 2))
                search_pos = hit + 6
        pos += 8 + chunk_len
    return {
        "file": path.name,
        "smf_format": fmt,
        "declared_tracks": num_tracks,
        "parsed_tracks": len(tracks),
        "ppq_division": division,
        "detected_bpm": bpm_list[:5] or [120.0],
        "tracks": tracks,
    }


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 midi_track_inspector.py song.mid")
        sys.exit(2)
    print(json.dumps(inspect_midi(Path(sys.argv[1])), indent=2))
