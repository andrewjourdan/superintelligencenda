"""Check the structure of all 50 generated state agreements in a TXT bundle."""
import argparse
from pathlib import Path
import re
import sys

STATES = dict(item.split(":") for item in (
    "AL:Alabama|AK:Alaska|AZ:Arizona|AR:Arkansas|CA:California|CO:Colorado|"
    "CT:Connecticut|DE:Delaware|FL:Florida|GA:Georgia|HI:Hawaii|ID:Idaho|"
    "IL:Illinois|IN:Indiana|IA:Iowa|KS:Kansas|KY:Kentucky|LA:Louisiana|"
    "ME:Maine|MD:Maryland|MA:Massachusetts|MI:Michigan|MN:Minnesota|MS:Mississippi|"
    "MO:Missouri|MT:Montana|NE:Nebraska|NV:Nevada|NH:New Hampshire|NJ:New Jersey|"
    "NM:New Mexico|NY:New York|NC:North Carolina|ND:North Dakota|OH:Ohio|"
    "OK:Oklahoma|OR:Oregon|PA:Pennsylvania|RI:Rhode Island|SC:South Carolina|"
    "SD:South Dakota|TN:Tennessee|TX:Texas|UT:Utah|VT:Vermont|VA:Virginia|"
    "WA:Washington|WV:West Virginia|WI:Wisconsin|WY:Wyoming"
).split("|"))
TITLE = re.compile(r"^ *STATE OF (.+?) \(([A-Z]{2})\) STANDALONE SUPERINTELLIGENCE NDA & IP AGREEMENT *$", re.M)
FIELDS = ("TRADE SECRET STATUTE", "E-SIGN / UETA STATUTE", "LIMITATION PERIOD",
          "DESIGNATED VENUE", "EFFECTIVE DATE", "DISCLOSING PARTY",
          "COMMERCIAL PORTFOLIO", "REGISTERED CONTACT", "PRIMARY DOMICILE",
          "AUTHORIZED SIGNATORY")
ARTICLES = ["I", "II", "III", "IV", "V", "VI", "VII"]


def validate(text):
    titles = list(TITLE.finditer(text))
    seen = set()
    errors = []
    for i, title in enumerate(titles):
        name, code = title.groups()
        end = titles[i + 1].start() if i + 1 < len(titles) else len(text)
        rule = "=" * 80
        section = text[title.end():end]
        lines = section.splitlines()[1:]
        number = f"[INDIVIDUAL STATE CONTRACT #{i + 1:02d} OF 50]"
        if len(lines) < 3 or lines[0].strip() != number or lines[1] != rule or rule not in lines[2:]:
            errors.append(f"{code}: check numbering and document boundaries")
            continue
        lines = lines[2:lines.index(rule, 2)]
        content = "\n".join(lines)
        if code in seen or i >= 50 or code != list(STATES)[i] or name != STATES.get(code, "").upper():
            errors.append(f"{code}: duplicate or incorrect state")
        seen.add(code)
        identifier = "SNDA-2026-STATE-" + code
        for field, expected in [("INSTRUMENT ID", identifier), ("State Instrument ID", identifier),
                                *((label, None) for label in FIELDS)]:
            values = [line.strip().split(":", 1)[1].strip() for line in lines
                      if line.strip().startswith(field + ":")]
            if len(values) != 1 or values[0] in ("", "undefined", "null") or (
                    expected is not None and values[0] != expected):
                errors.append(f"{code}: check {field}")
        articles = re.findall(r"^ARTICLE ([IVX]+) — .+$", content, re.M)
        if articles != ARTICLES or "PREAMBLE:" not in lines:
            errors.append(f"{code}: check preamble and articles I–VII")
        clauses = re.findall(r"^  (\d+\.\d+) \S", content, re.M)
        if clauses != "1.1 1.2 2.1 2.2 3.1 4.1 4.2 4.3 4.4 5.1 5.2".split():
            errors.append(f"{code}: check numbered clauses")
        if not re.search(r"^  Disclosing Party Signatory: +\S", content, re.M):
            errors.append(f"{code}: missing signature field")
    errors.extend(f"{code}: missing state" for code in sorted(STATES.keys() - seen))
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bundle", nargs="?", type=Path, help="UTF-8 TXT file, default stdin")
    args = parser.parse_args()
    try:
        text = args.bundle.read_text(encoding="utf-8") if args.bundle else sys.stdin.read()
    except (OSError, UnicodeError):
        print("Cannot read UTF-8 bundle.", file=sys.stderr)
        return 2
    errors = validate(text)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("All 50 state agreement structures passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
