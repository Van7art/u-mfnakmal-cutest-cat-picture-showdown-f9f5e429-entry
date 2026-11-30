# Notes — Cutest Cat Picture Showdown

Competition: `u-mfnakmal-cutest-cat-picture-showdown-f9f5e429`
("Cutest Cat Picture Showdown", program/v1, $2, entries close
2026-12-01T12:10Z / 20:10 WITA 1 Dec 2026).

## Variants (all drawn in code by gen.py, Pillow only, deterministic)

- **vA — orange tabby in a cardboard box** (15,614 bytes,
  sha256 `007f59155f86ac1162b63364335d577e3fc77a9d1e5395e0fb691fc6b3c108d2`).
  Warm sunny scene, big green eyes, heart sticker on the box. Weakness:
  the mouth is barely visible and the whiskers are cut off by the box edge.
- **vB — white kitten yawning in a pink blanket** (16,030 bytes,
  sha256 `2e4ef0759f773f56f40af8fd8b46bcaa4773a5f23a63a55a5425739d9901fe14`).
  Sleepy-happy closed eyes, yarn ball. Weakness: the ears read oddly
  against the window frame and the yarn ball is half hidden.
- **vC — grey kitten under the moon with a fish toy (CHOSEN)** (19,258 bytes,
  sha256 `9ea9c837b92084c2645138c7fb3763dd3d591c0a7cebc5dd0b1e2cd65f7747d3`).
  Big glossy blue eyes, full muzzle, visible smile, white whiskers, moon
  and stars, green hill, little pink heart. Clearest face at a glance and
  the most memorable little story of the three.

## Why vC

The judge weighs cuteness at a glance first, then a clear idea in the
frame. vC wins on both: the face fills the frame, the eyes are the
biggest and glossiest of the three variants, and the night scene with
the fish toy gives the picture one clear, charming idea instead of just
a portrait.

## Verification

- `python3 main.py` run twice (two different output dirs): byte-identical
  output, sha256 `9ea9c837b92084c2645138c7fb3763dd3d591c0a7cebc5dd0b1e2cd65f7747d3`.
- Output: 1024×1024 PNG, 19,258 bytes (gate: ≤1024×1024, ≤1,048,576 bytes).
- All three variant PNGs were opened and visually inspected in this session.

## Build note (coordinator rewrite)

The first builder session that drafted this entry was lost to a daemon
restart before its usage rows were recorded, so this copy was rewritten
from scratch in the coordinator's own recorded session (same drawing
code, same variants) so the entry can be bundled with a session whose
usage rows exist. The rewrite was verified byte-for-byte: all three
regenerated PNGs match the original variants' sha256 exactly. The
README footer referral code was also corrected to the account's own
code (4e96xqxt).
