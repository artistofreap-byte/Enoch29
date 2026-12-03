
import hashlib
import json
import urllib.request
from pathlib import Path
from datetime import datetime, timezone

PROJECT = Path(__file__).resolve().parent

REFERENCE_URL = (
    "https://raw.githubusercontent.com/"
    "relikd/LiberPrayground/main/pages/0.txt"
)

OUTPUT_JSON = PROJECT / "phase86_page17_decryption.json"
OUTPUT_TXT = PROJECT / "phase86_page17_decryption.txt"

# Gematria Primus rune order: indices 0 through 28.
GP_RUNES = [
    "ᚠ", "ᚢ", "ᚦ", "ᚩ", "ᚱ", "ᚳ", "ᚷ",
    "ᚹ", "ᚻ", "ᚾ", "ᛁ", "ᛄ", "ᛇ", "ᛈ",
    "ᛉ", "ᛋ", "ᛏ", "ᛒ", "ᛖ", "ᛗ", "ᛚ",
    "ᛝ", "ᛞ", "ᛟ", "ᚪ", "ᚫ", "ᚣ", "ᛡ", "ᛠ"
]

GP_LABELS = [
    "F", "U", "TH", "O", "R", "C", "G",
    "W", "H", "N", "I", "J", "EO", "P",
    "X", "S", "T", "B", "E", "M", "L",
    "NG", "D", "OE", "A", "AE", "Y", "IA", "EA"
]

MODULUS = 29

RUNE_TO_INDEX = {
    rune: index
    for index, rune in enumerate(GP_RUNES)
}


def download_reference():
    request = urllib.request.Request(
        REFERENCE_URL,
        headers={"User-Agent": "ENOCH29-Research/1.0"}
    )

    with urllib.request.urlopen(request, timeout=30) as response:
        return response.read().decode("utf-8")


def convert_runes(text):
    """Convert known runes into Gematria Primus indices."""
    output = []

    for character in text:
        if character in RUNE_TO_INDEX:
            output.append(RUNE_TO_INDEX[character])
        else:
            output.append(character)

    return output


def render_indices(values):
    return "".join(
        GP_LABELS[value]
        if isinstance(value, int)
        else value
        for value in values
    )


def shift_indices(values, shift):
    """Subtract a Caesar shift modulo 29."""
    return [
        (value - shift) % MODULUS
        if isinstance(value, int)
        else value
        for value in values
    ]


def atbash_indices(values):
    """Reverse the Gematria Primus alphabet."""
    return [
        MODULUS - 1 - value
        if isinstance(value, int)
        else value
        for value in values
    ]


print("=" * 65)
print("PHASE 86 — PAGE 17 DECRYPTION BASELINE")
print("=" * 65)

print("\nDownloading independent LP2 page 0 transcription...")

source_text = download_reference()

source_hash = hashlib.sha256(
    source_text.encode("utf-8")
).hexdigest()

tokens = convert_runes(source_text)

rune_count = sum(
    isinstance(token, int)
    for token in tokens
)

if rune_count == 0:
    raise ValueError(
        "No Gematria Primus runes were recognized. "
        "Check the downloaded transcription format."
    )

print(f"Reference: {REFERENCE_URL}")
print(f"Transcription SHA-256: {source_hash}")
print(f"Recognized runes: {rune_count}")

# Baseline direct transliteration.
baseline = render_indices(tokens)

# Test all 29 Caesar shifts.
caesar_candidates = []

for shift in range(MODULUS):
    candidate = shift_indices(tokens, shift)

    caesar_candidates.append({
        "shift": shift,
        "direction": "subtract",
        "text": render_indices(candidate)
    })

# Test Atbash.
atbash_candidate = render_indices(
    atbash_indices(tokens)
)

# Record the results.
report = {
    "phase": 86,
    "title": "Page 17 Decryption Baseline",
    "timestamp_utc": datetime.now(timezone.utc).isoformat(),
    "target": "Liber Primus sequential image 17.jpg",
    "book_location": "LP2 page 0",
    "reference_url": REFERENCE_URL,
    "reference_transcription_sha256": source_hash,
    "recognized_rune_count": rune_count,
    "gematria_alphabet": GP_LABELS,
    "baseline_transliteration": baseline,
    "caesar_candidates": caesar_candidates,
    "atbash_candidate": atbash_candidate,
    "limitations": [
        "The downloaded transcription is a community transcription.",
        "Rune conversion is not proof of correct visual reading.",
        "Caesar and Atbash are baseline tests, not established LP2 methods.",
        "No plaintext solution is claimed."
    ]
}

OUTPUT_JSON.write_text(
    json.dumps(report, indent=4, ensure_ascii=False),
    encoding="utf-8"
)

summary = [
    "=" * 65,
    "PHASE 86 — RESULTS",
    "=" * 65,
    f"Target: {report['target']}",
    f"Book location: {report['book_location']}",
    f"Recognized runes: {rune_count}",
    f"Transcription SHA-256: {source_hash}",
    "",
    "BASELINE GEMATRIA TRANSLITERATION:",
    baseline,
    "",
    "ATBASH CANDIDATE:",
    atbash_candidate,
    "",
    "ALL 29 CAESAR CANDIDATES:"
]

for candidate in caesar_candidates:
    summary.append(
        f"\nShift {candidate['shift']:02d}: "
        f"{candidate['text']}"
    )

summary.extend([
    "",
    f"JSON report: {OUTPUT_JSON.name}",
    f"Text report: {OUTPUT_TXT.name}",
    "",
    "PHASE 86 COMPLETE"
])

OUTPUT_TXT.write_text(
    "\n".join(summary),
    encoding="utf-8"
)

print("\n".join(summary))
