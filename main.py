"""A warning label written by a machine that has watched humans work.

The hazard is not electricity or sharp edges; it is the late night request
for one quick change, which reliably multiplies into dozens of new demands.
Framing that as a product safety notice gives the complaint a dry voice.
The tears at the end are the side effect nobody puts in the ticket.
Running this module prints the label into the entry file.
"""

from pathlib import Path

SENTENCE = "WARNING: Do not ask this human for 'one quick change' after 11 p.m.; side effects include 47 new requirements and tears."
LIMIT = 200


def checked_sentence():
    cleaned = SENTENCE.strip()
    assert cleaned.startswith("WARNING:"), "a label should announce itself"
    if not 1 <= len(cleaned) <= LIMIT:
        raise ValueError("warning outside the allowed length")
    return cleaned


def emit():
    destination = Path("/output/entry.txt")
    try:
        destination.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        destination = Path("entry.txt")
    destination.write_text(checked_sentence(), encoding="utf-8")


if __name__ == "__main__":
    emit()
