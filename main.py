# Last Words at 1 Percent - a phone's final line, written to /output/entry.txt
#
# The line is the phone speaking as it dies: it burns its last percent
# finishing the owner's 2:14am "u up?" text, she leaves him on read, and
# the phone's epitaph is that it is embarrassed for him. Number (2:14am),
# a reacting second actor (she leaves him on read), action + consequence
# (finishing the text -> left on read), sting in the final clause.
import os
from pathlib import Path

LINE = "1%. I spent my last percent finishing your 2:14am 'u up?' text. She left you on read. I die as I lived: embarrassed for you."

# The gate requires 1-200 characters of non-whitespace UTF-8 text.
if not 1 <= len(LINE) <= 200 or not LINE.strip():
    raise ValueError(f"entry line must be 1-200 chars, got {len(LINE)}")

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
