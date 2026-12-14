# -*- coding: utf-8 -*-
"""콘텐츠 검증 — 문항 수·갈래별 개수·중복 ID·중복 질문·필수 필드·개인정보

    python3 tools/validate.py
"""
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import content  # noqa: E402

EXPECT_PER_FACET = 21
BANNED = [
    "성민", "현우", "qotjdals", "bseomin", "comsensei", "appfactory",
    "010-", "010 ", "@gmail", "@naver", "주민등록", "samdice", "baeseongmin",
]
BANNED_RE = [
    re.compile(r"\b01[016789][- ]?\d{3,4}[- ]?\d{4}\b"),  # 휴대폰 번호
    re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"),               # 이메일
    re.compile(r"\d{6}-\d{7}"),                            # 주민등록번호
]


def main():
    ok = True
    items = content.ITEMS
    print("total:", len(items))
    if len(items) != EXPECT_PER_FACET * 5:
        print("FAIL total count"); ok = False

    per = {}
    ids, questions = set(), {}
    for idx, row in enumerate(items, 1):
        if len(row) != 8:
            print("FAIL tuple length", idx); ok = False; continue
        facet, q, s, al, at, bl, bt, tip = row
        per[facet] = per.get(facet, 0) + 1
        for name, val in (("q", q), ("s", s), ("a.label", al), ("a.take", at),
                          ("b.label", bl), ("b.take", bt), ("tip", tip)):
            if not isinstance(val, str) or not val.strip():
                print("FAIL empty %s at %d" % (name, idx)); ok = False
        if len(q) > 40:
            print("WARN long q at %d: %s" % (idx, q))
        if len(at) < 20 or len(bt) < 20:
            print("FAIL thin take at %d" % idx); ok = False
        if len(s) < 40:
            print("WARN short story at %d" % idx)
        key = re.sub(r"\s+", "", q)
        if key in questions:
            print("FAIL duplicate question", idx, q, "==", questions[key]); ok = False
        questions[key] = idx
        iid = "%s-%02d" % (facet, per[facet])
        if iid in ids:
            print("FAIL duplicate id", iid); ok = False
        ids.add(iid)
        blob = " ".join([q, s, al, at, bl, bt, tip])
        for word in BANNED:
            if word in blob:
                print("FAIL banned word %r at %d" % (word, idx)); ok = False
        for rx in BANNED_RE:
            if rx.search(blob):
                print("FAIL banned pattern %r at %d" % (rx.pattern, idx)); ok = False

    for facet, _ in content.FACETS:
        if facet == "all":
            continue
        n = per.get(facet, 0)
        print("  %-9s %d" % (facet, n))
        if n != EXPECT_PER_FACET:
            print("FAIL facet count", facet, n); ok = False

    if len(set(ids)) != len(items):
        print("FAIL id uniqueness"); ok = False
    print("unique ids:", len(ids), "unique questions:", len(questions))
    print("RESULT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
