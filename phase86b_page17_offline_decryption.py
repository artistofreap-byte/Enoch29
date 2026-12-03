
import json
import hashlib
from pathlib import Path
from datetime import datetime, timezone

PROJECT = Path(__file__).resolve().parent

OUTPUT_JSON = PROJECT / "phase86b_page17_results.json"
OUTPUT_TXT = PROJECT / "phase86b_page17_results.txt"

# Canonical Gematria Primus order, indices 0–28.
RUNES = [
    "ᚠ", "ᚢ", "ᚦ", "ᚩ", "ᚱ", "ᚳ", "ᚷ",
    "ᚹ", "ᚻ", "ᚾ", "ᛁ", "ᛄ", "ᛇ", "ᛈ",
    "ᛉ", "ᛋ", "ᛏ", "ᛒ", "ᛖ", "ᛗ", "ᛚ",
    "ᛝ", "ᛞ", "ᛟ", "ᚪ", "ᚫ", "ᚣ", "ᛡ", "ᛠ"
]

LABELS = [
    "F", "U", "TH", "O", "R", "C", "G",
    "W", "H", "N", "I", "J", "EO", "P",
    "X", "S", "T", "B", "E", "M", "L",
    "NG", "D", "OE", "A", "AE", "Y", "IA", "EA"
]

MOD = 29

# LP2 page 0 / sequential image 17.
# Community transcription, preserving word and line separators.
SOURCE = """\
ᛋᚻᛖᚩᚷᛗᛡᚠ-ᛋᚣᛖᛝᚳ.ᚦᛄᚷᚫ-ᚠᛄᛟ-/
ᚩᚾᚦ-ᚾᛖᚹᛒᚪᛋᛟᛇᛁᛝᚢ-ᚾᚫᚷᛁᚦ-ᚻᛒᚾᛡ-/
ᛈᛒᚾ-ᛇᛄᚦ-ᚪᛝᚣᛉ-ᛒᛞᛈ-ᛖᛡᚠᛉᚷᚠ-/
ᛋᛈᛏᚠᛈᚢᛝᚣᛝᛉᛡ-ᚣᚻ-ᛒᚢ-ᚷᚩᛈ-ᛝᚫᚦ-ᛁ/
ᚫᚻᛉᚦᛈᚷ-ᚣᚠᛝᚳᛄ-ᚦᚪᛗᛁᛝᛁᛡᚣ-ᚻᛇ-ᛏᚻᚫ/
ᛡ-ᛉᚣ-ᛖᚢᛝ-ᚳᚠᚾ-ᛇᚦᛄᛁᚦ-ᚦᛈ-ᚣᛝᛠ-ᚣᚾ/
ᛖᚣ-ᛞᛉᛝᚹ-ᛒᚳᛉᛞᛒᚠ-ᛗᛏᚾᛖ-ᛠᛄᚾᛚᚷ/
ᛒ-ᛉᚷᚦ.ᚣᛁᛞᚪ-ᛝᚷᛗᛄᚱᚩᛚᛇ-ᚣᛏᛈᛁᚦᛞᛄ-/
ᛟᚻᛚ-ᛠ-ᚠᛉᚫᛈᚷᛉ-ᚠᛚᚹᛇᛏᚫ-ᚠᚷᚾ-ᛗᛇᛚᚾ-/
ᛝᛗᚠᚱᛡ-ᚪᛋ-ᛠᛗᛝᛉᛉᛇᛞᛒ-ᛟᛞᛗᚩ-ᛠ/
ᛇᚻ-ᛞᛝᚷ-ᛟᛝᛚᚢᚱᚾᛏ-ᚫᛋᚣᚢᚻᚱᛏ-ᚻᚳ-ᛋᛟ/
ᛏᛟᛝᚢᚱ-ᛋ-ᚠᚩᛖᚹᛠᛟᛚᚠᚫ-ᛗᚱᛝ-ᛞᚪᛗᚱ-ᚹ/"""

RUNE_TO_INDEX = {
    rune: index for index, rune in enumerate(RUNES)
}


def convert(text):
    return [
        RUNE_TO_INDEX[ch] if ch in RUNE_TO_INDEX else ch
        for ch in text
    ]


def render(values):
    return "".join(
        LABELS[value] if isinstance(value, int) else value
        for value in values
    )


def caesar(values, shift):
    return [
        (value - shift) % MOD if isinstance(value, int) else value
        for value in values
    ]


def atbash(values):
    return [
        MOD - 1 - value if isinstance(value, int) else value
        for value in values
    ]


tokens = convert(SOURCE)

recognized = sum(isinstance(x, int) for x in tokens)
unknown_runes = sorted({
    ch for ch in SOURCE
    if ch not in RUNE_TO_INDEX
    and ch not in "-./\n "
})

source_hash = hashlib.sha256(
    SOURCE.encode("utf-8")
).hexdigest()

baseline = render(tokens)

candidates = []

for shift in range(MOD):
    candidates.append({
        "shift": shift,
        "plaintext_candidate": render(caesar(tokens, shift))
    })

atbash_result = render(atbash(tokens))

report = {
    "phase": "86B",
    "target": "Sequential image 17 / LP2 page 0",
    "source_type": "Community rune transcription",
    "source_text_sha256": source_hash,
    "recognized_runes": recognized,
    "unrecognized_characters": unknown_runes,
    "gematria_order": LABELS,
    "baseline": baseline,
    "caesar_candidates": candidates,
    "atbash_candidate": atbash_result,
    "status": "BASELINE TESTS COMPLETE",
    "limitations": [
        "No plaintext solution is established.",
        "Caesar and Atbash are exploratory tests.",
        "Community transcription is not original-source authorship.",
        "Word and line separators are preserved."
    ],
    "timestamp_utc": datetime.now(timezone.utc).isoformat()
}

OUTPUT_JSON.write_text(
    json.dumps(report, indent=4, ensure_ascii=False),
    encoding="utf-8"
)

lines = [
    "PHASE 86B — PAGE 17 OFFLINE DECRYPTION",
    "=" * 55,
    f"Recognized runes: {recognized}",
    f"Source transcription SHA-256: {source_hash}",
    "",
    "BASELINE:",
    baseline,
    "",
    "ATBASH:",
    atbash_result,
    "",
    "ALL CAESAR SHIFTS:"
]

for item in candidates:
    lines.append(
        f"\nShift {item['shift']:02d}: "
        f"{item['plaintext_candidate']}"
    )

lines.extend([
    "",
    "JSON:", OUTPUT_JSON.name,
    "TEXT:", OUTPUT_TXT.name,
    "",
    "PHASE 86B COMPLETE"
])

OUTPUT_TXT.write_text("\n".join(lines), encoding="utf-8")

print("\n".join(lines))
