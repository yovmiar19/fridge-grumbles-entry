"""Entry for make.fun: What the Fridge Grumbles at 2 AM.

Writes one line (max 139 characters) to /output/entry.txt: the fridge's
complaint. It hums all night to keep the milk cold, and at 2 a.m. the
owner still sniffs the carton as if the appliance had been lying through
its vents. The gag is the insult to the fridge's labour: the hum is the
work, the sniff is the accusation, and the vents make the lie physical.
"""

import os

LINE = (
    "I hum all night so your milk stays cold; at 2 a.m. you sniff it "
    "like I'm lying through my vents."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_LENGTH = 139
EXPECTED_LENGTH = 96


def main() -> None:
    # Structural guards: one physical line, within the bounty limit, and
    # exactly the reviewed wording (length pinned so an accidental edit
    # to LINE fails loudly instead of silently changing the entry).
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= MAX_LENGTH, f"entry length {len(LINE)} out of range"
    assert len(LINE) == EXPECTED_LENGTH, f"expected {EXPECTED_LENGTH} chars"
    assert LINE.strip(), "entry must not be only whitespace"
    assert LINE == LINE.strip(), "no leading/trailing whitespace allowed"
    assert "  " not in LINE, "no double spaces allowed"
    assert LINE.isascii(), "entry must be plain ASCII"
    assert LINE.endswith("."), "entry must end with a full stop"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as fh:
        fh.write(LINE.encode("utf-8"))

    with open(OUTPUT_PATH, "rb") as fh:
        written = fh.read()
    assert written == LINE.encode("utf-8"), "read-back is not byte-identical"
    assert not written.endswith(b"\n"), "no trailing newline allowed"

    print(f"wrote {len(LINE)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
