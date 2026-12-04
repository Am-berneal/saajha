"""Real failure fixtures: every hold-out sentence, run through the offline rule parser.

The hold-out set (eval/holdout.jsonl) was written after the parser was frozen.
12 of 20 pass. The 8 that fail are kept here on purpose, marked xfail(strict=True):

* they document exactly what the rule parser cannot do today, and
* if a future change fixes one, pytest reports XPASS as a failure, so the
  list (and the README) must be updated instead of drifting out of date.

A wrong parse must never reach an invoice silently: the app shows every draft
to the owner, and asks a question when a rate or quantity is missing.
"""
import json
from pathlib import Path

import pytest

from saajha_core.numparse import parse_bill

HOLDOUT = Path(__file__).resolve().parent.parent / "eval" / "holdout.jsonl"

# id -> what the parser gets wrong (measured; see README "Known failures")
KNOWN_FAILURES = {
    "H003": "'ek darjan' (one dozen) read as qty 1, not 12",
    "H004": "packs x per-pack ('2 peti, 50 per peti') not multiplied",
    "H005": "English number words ('four hundred') after 'rate' not read",
    "H009": "returns ('minus 5 return') not subtracted from qty",
    "H010": "'poune do sau' (175) read as 200",
    "H011": "Devanagari 'sava sau' (125) read as 100",
    "H013": "two buyers in one sentence: second buyer's items merged in",
    "H017": "rates listed after items ('saree 900 dupatta 250') mis-paired",
}


def _cases():
    for line in HOLDOUT.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        g = json.loads(line)
        marks = []
        if g["id"] in KNOWN_FAILURES:
            marks.append(pytest.mark.xfail(strict=True, reason=KNOWN_FAILURES[g["id"]]))
        yield pytest.param(g, id=g["id"], marks=marks)


@pytest.mark.parametrize("gold", list(_cases()))
def test_holdout_sentence(gold):
    d = parse_bill(gold["utterance"])
    got = sorted((i.get("qty"), i.get("rate")) for i in d["items"] if i.get("qty") and i.get("rate"))
    want = sorted((i["qty"], i["rate"]) for i in gold["items"] if i["rate"] is not None)
    assert (d.get("buyer") or {}).get("name") == gold["buyer"]
    assert got == want
