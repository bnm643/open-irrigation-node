# SPDX-License-Identifier: Apache-2.0
"""Canonical bytes and Ed25519 signatures for an irrigation reading.

Version 1 of this project's payload. It is a project format, not an
industry standard. The demo key below is published on purpose and must
never be installed on a meter.

Signed bytes are the 48-byte header. The 64-byte signature follows.
Multi-byte integers are little-endian. See docs/data-format-and-signing.md.
"""

from __future__ import annotations

import argparse
import base64
import hashlib
import json
import struct
from pathlib import Path

from cryptography.hazmat.primitives.asymmetric.ed25519 import (
    Ed25519PrivateKey,
    Ed25519PublicKey,
)

MAGIC = b"OI"
VERSION = 1
HEADER = struct.Struct("<2sBB8sIIBBHiHH16s")
SIGNATURE_LEN = 64
PACKET_LEN = HEADER.size + SIGNATURE_LEN

# Any 32 bytes is a valid Ed25519 seed. This one is a test vector.
DEMO_SEED = bytes.fromhex("01" * 32)

SOURCES = {
    "camera_totalizer": 0,
    "pulse_totalizer": 1,
    "current_4_20": 2,
    "level_head": 3,
}
SOURCE_NAMES = {value: name for name, value in SOURCES.items()}

UNITS = {
    "us_gallons": 0,
    "cubic_feet": 1,
    "milli_acre_feet": 2,
    "milli_cfs": 3,
    "millimeters": 4,
    "pulses": 5,
    "microamperes": 6,
}
UNIT_NAMES = {value: name for name, value in UNITS.items()}

FLAG_PHOTO = 1 << 0
FLAG_TAMPER = 1 << 1
FLAG_LOW_BATTERY = 1 << 2

STATUS_OK = 0
STATUS_SENSOR_FAULT = 1
STATUS_LOW_CONFIDENCE = 2


def demo_private_key() -> Ed25519PrivateKey:
    return Ed25519PrivateKey.from_private_bytes(DEMO_SEED)


def public_bytes(public_key: Ed25519PublicKey) -> bytes:
    return public_key.public_bytes_raw()


def node_key_id(public_key: Ed25519PublicKey) -> bytes:
    return hashlib.sha256(public_bytes(public_key)).digest()[:8]


def _flags(photo_hash: bytes, tamper: bool, low_battery: bool) -> int:
    flags = 0
    if photo_hash:
        flags |= FLAG_PHOTO
    if tamper:
        flags |= FLAG_TAMPER
    if low_battery:
        flags |= FLAG_LOW_BATTERY
    return flags


def encode_header(
    *,
    node_id: bytes,
    counter: int,
    unix_time: int,
    source: str,
    unit: str,
    value: int,
    battery_mv: int,
    status: int = STATUS_OK,
    photo_hash: bytes = b"",
    tamper: bool = False,
    low_battery: bool = False,
) -> bytes:
    if len(node_id) != 8:
        raise ValueError("node id must be 8 bytes")
    if not 0 <= counter <= 0xFFFFFFFF:
        raise ValueError("counter must fit in uint32")
    if not 0 <= unix_time <= 0xFFFFFFFF:
        raise ValueError("unix_time must fit in uint32")
    if source not in SOURCES:
        raise ValueError(f"unknown source {source}")
    if unit not in UNITS:
        raise ValueError(f"unknown unit {unit}")
    if not -0x80000000 <= value <= 0x7FFFFFFF:
        raise ValueError("value must fit in int32")
    if not 0 <= battery_mv <= 0xFFFF:
        raise ValueError("battery_mv must fit in uint16")
    if not 0 <= status <= 0xFFFF:
        raise ValueError("status must fit in uint16")
    if photo_hash and len(photo_hash) != 16:
        raise ValueError("photo hash must be 16 bytes or empty")
    digest = photo_hash if photo_hash else bytes(16)
    return HEADER.pack(
        MAGIC,
        VERSION,
        _flags(photo_hash, tamper, low_battery),
        node_id,
        counter,
        unix_time,
        SOURCES[source],
        UNITS[unit],
        0,
        value,
        battery_mv,
        status,
        digest,
    )


def sign_reading(header: bytes, private_key: Ed25519PrivateKey) -> bytes:
    if len(header) != HEADER.size:
        raise ValueError("header must be 48 bytes")
    return header + private_key.sign(header)


def split_packet(packet: bytes) -> tuple[bytes, bytes]:
    if len(packet) != PACKET_LEN:
        raise ValueError(f"packet must be {PACKET_LEN} bytes")
    return packet[: HEADER.size], packet[HEADER.size :]


def verify_packet(packet: bytes, public_key: Ed25519PublicKey) -> dict:
    """Verify signature, magic, version, key id, and reserved field.

    Counter order is the caller's job: pass the last accepted counter to
    `require_newer`. Returns the decoded fields. Raises on any failure.
    """
    header, signature = split_packet(packet)
    public_key.verify(signature, header)
    (
        magic,
        version,
        flags,
        key_id,
        counter,
        unix_time,
        source,
        unit,
        reserved,
        value,
        battery_mv,
        status,
        photo,
    ) = HEADER.unpack(header)
    if magic != MAGIC:
        raise ValueError("bad magic")
    if version != VERSION:
        raise ValueError("unsupported version")
    if reserved != 0:
        raise ValueError("reserved field must be zero in version 1")
    if key_id != node_key_id(public_key):
        raise ValueError("node id does not match the enrolled public key")
    photo_present = bool(flags & FLAG_PHOTO)
    if photo_present and photo == bytes(16):
        raise ValueError("photo flag set but hash is empty")
    if not photo_present and photo != bytes(16):
        raise ValueError("photo hash must be zero when the flag is clear")
    if source not in SOURCE_NAMES or unit not in UNIT_NAMES:
        raise ValueError("unknown source or unit code")
    if status not in (STATUS_OK, STATUS_SENSOR_FAULT, STATUS_LOW_CONFIDENCE):
        raise ValueError("unknown status")
    return {
        "schema": "oit.reading.v1",
        "node_key_id": key_id.hex(),
        "public_key": public_bytes(public_key).hex(),
        "counter": counter,
        "unix_time": unix_time,
        "source": SOURCE_NAMES[source],
        "unit": UNIT_NAMES[unit],
        "value": value,
        "battery_mV": battery_mv,
        "status": status,
        "flags": {
            "photo_hash": photo_present,
            "tamper": bool(flags & FLAG_TAMPER),
            "low_battery": bool(flags & FLAG_LOW_BATTERY),
        },
        "photo_hash": photo.hex() if photo_present else None,
        "signature": base64.b64encode(signature).decode("ascii"),
    }


def require_newer(counter: int, last_accepted: int | None) -> None:
    if last_accepted is not None and counter <= last_accepted:
        raise ValueError("counter is not newer than the last accepted reading")


def packet_to_json(packet: bytes, public_key: Ed25519PublicKey) -> dict:
    return verify_packet(packet, public_key)


def demo_packet() -> bytes:
    """One stable reading signed by the published demo key."""
    private_key = demo_private_key()
    photo = hashlib.sha256(b"demo-dial-jpeg").digest()[:16]
    header = encode_header(
        node_id=node_key_id(private_key.public_key()),
        counter=1,
        unix_time=1765141200,
        source="pulse_totalizer",
        unit="pulses",
        value=48211,
        battery_mv=3310,
        status=STATUS_OK,
        photo_hash=photo,
        tamper=False,
        low_battery=False,
    )
    return sign_reading(header, private_key)


def write_demo(path: Path) -> None:
    packet = demo_packet()
    public_key = demo_private_key().public_key()
    document = packet_to_json(packet, public_key)
    document["packet_hex"] = packet.hex()
    document["note"] = (
        "Signed by the published demo seed 0x01 repeated 32 times. "
        "Not a meter key."
    )
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(document, indent=2) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Write the demo signed reading")
    parser.add_argument("--example", type=Path, required=True)
    args = parser.parse_args()
    write_demo(args.example)


if __name__ == "__main__":
    main()
