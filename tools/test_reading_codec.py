# SPDX-License-Identifier: Apache-2.0
"""Round-trip the version-1 reading and reject tampering and replay."""

import hashlib
from pathlib import Path

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

from reading_codec import (
    HEADER,
    PACKET_LEN,
    demo_packet,
    demo_private_key,
    encode_header,
    node_key_id,
    require_newer,
    sign_reading,
    verify_packet,
    write_demo,
)


def main() -> None:
    if HEADER.size != 48 or PACKET_LEN != 112:
        raise SystemExit((HEADER.size, PACKET_LEN))

    private_key = demo_private_key()
    public_key = private_key.public_key()
    packet = demo_packet()
    fields = verify_packet(packet, public_key)
    if fields["counter"] != 1 or fields["value"] != 48211:
        raise SystemExit(fields)
    if fields["source"] != "pulse_totalizer" or fields["unit"] != "pulses":
        raise SystemExit(fields)
    if fields["unix_time"] != 1765141200 or fields["battery_mV"] != 3310:
        raise SystemExit(fields)
    if not fields["flags"]["photo_hash"] or fields["flags"]["tamper"]:
        raise SystemExit(fields)
    expected_photo = hashlib.sha256(b"demo-dial-jpeg").digest()[:16].hex()
    if fields["photo_hash"] != expected_photo:
        raise SystemExit(fields["photo_hash"])

    require_newer(fields["counter"], None)
    require_newer(2, 1)
    try:
        require_newer(1, 1)
    except ValueError:
        pass
    else:
        raise SystemExit("replay was accepted")

    flipped = bytearray(packet)
    flipped[24] ^= 0x01
    try:
        verify_packet(bytes(flipped), public_key)
    except InvalidSignature:
        pass
    else:
        raise SystemExit("tampered value verified")

    other = Ed25519PrivateKey.generate()
    try:
        verify_packet(packet, other.public_key())
    except InvalidSignature:
        pass
    else:
        raise SystemExit("wrong key verified")

    header = encode_header(
        node_id=node_key_id(public_key),
        counter=2,
        unix_time=1765142100,
        source="level_head",
        unit="millimeters",
        value=152,
        battery_mv=3280,
    )
    bare = sign_reading(header, private_key)
    bare_fields = verify_packet(bare, public_key)
    if bare_fields["photo_hash"] is not None or bare_fields["value"] != 152:
        raise SystemExit(bare_fields)

    bad_status = encode_header(
        node_id=node_key_id(public_key),
        counter=3,
        unix_time=1765143000,
        source="pulse_totalizer",
        unit="pulses",
        value=10,
        battery_mv=3300,
        status=9,
    )
    try:
        verify_packet(sign_reading(bad_status, private_key), public_key)
    except ValueError:
        pass
    else:
        raise SystemExit("unknown status was accepted")

    root = Path(__file__).resolve().parents[1]
    example = root / "examples" / "reading.v1.json"
    write_demo(example)
    print("reading ok")
    print(example)


if __name__ == "__main__":
    main()
