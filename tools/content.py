# -*- coding: utf-8 -*-
"""결혼·부부 논쟁 콘텐츠 정의.

수정한 뒤에는 `python3 tools/build.py`로 data.js와 index.html 목록을 다시 만든다.
"""

import items_a
import items_b

SITE_KEY = "marriage-debate"
BADGE_ALL = "전체"

FACETS = [
    ("all", "전체"),
    ("finance", "돈·생활비"),
    ("family", "시댁·처가·명절"),
    ("chores", "가사·육아·일상"),
    ("boundary", "이성·친구·사생활"),
    ("values", "결혼준비·가치관"),
]

ITEMS = (
    items_a.FINANCE
    + items_a.FAMILY
    + items_a.CHORES
    + items_b.BOUNDARY
    + items_b.VALUES
)
