# -*- coding: utf-8 -*-
"""og.png (1200x630) 생성 — 결혼·부부 논쟁

    python3 tools/make_og.py
"""
import pathlib

from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
F = "/workspace/fonts/"
OUT = pathlib.Path(__file__).resolve().parent.parent / "og.png"

ink = (11, 18, 32)
deep = (110, 23, 50)
wine = (139, 30, 63)
soft = (251, 225, 233)
cream = (253, 248, 249)
sub = (107, 114, 128)


def font(size, weight=700):
    return ImageFont.truetype(F + "NotoSansKR-%s.ttf" % weight, size)


img = Image.new("RGB", (W, H), wine)
d = ImageDraw.Draw(img)

for y in range(H):
    t = y / H
    r = int(wine[0] + (deep[0] - wine[0]) * t)
    g = int(wine[1] + (deep[1] - wine[1]) * t)
    b = int(wine[2] + (deep[2] - wine[2]) * t)
    d.line([(0, y), (W, y)], fill=(r, g, b))

d.text((82, 96), "명절·생활비·육아·시댁", font=font(32, 500), fill=soft)
d.text((78, 146), "결혼·부부 논쟁", font=font(92, 700), fill=(255, 255, 255))
d.text((84, 288), "명절 당일 양가 vs 각자 본가", font=font(33, 500), fill=(250, 235, 240))
d.text((84, 336), "월급 한 통장 vs 각자 관리", font=font(33, 500), fill=(250, 235, 240))
d.text((84, 384), "각방 vs 같이 자기", font=font(33, 500), fill=(250, 235, 240))
d.text((84, 470), "사연 105개 · A/B 투표 · 폰 하나로", font=font(38, 700), fill=(255, 255, 255))
d.text((84, 532), "marriage-debate.pages.dev", font=font(28, 500), fill=(242, 205, 216))

# 오른쪽 카드
x0, y0, x1, y1 = 790, 78, 1140, 600
d.rounded_rectangle([x0 + 6, y0 + 10, x1 + 6, y1 + 10], radius=26, fill=(88, 18, 40))
d.rounded_rectangle([x0, y0, x1, y1], radius=26, fill=cream)

pad = 24
d.text((x0 + pad, y0 + 22), "오늘의 사연", font=font(21, 500), fill=sub)
d.text((x0 + pad, y0 + 52), "월급은 어떻게", font=font(31, 700), fill=ink)
d.text((x0 + pad, y0 + 92), "모을까?", font=font(31, 700), fill=ink)

d.rounded_rectangle([x0 + pad, y0 + 148, x1 - pad, y0 + 300], radius=14, fill=(255, 255, 255), outline=(238, 220, 226), width=2)
d.text((x0 + pad + 14, y0 + 160), "결혼 2년 차 부부.", font=font(18, 500), fill=(55, 65, 81))
d.text((x0 + pad + 14, y0 + 192), "한 사람은 공동 통장,", font=font(18, 500), fill=(55, 65, 81))
d.text((x0 + pad + 14, y0 + 220), "다른 사람은 각자 관리.", font=font(18, 500), fill=(55, 65, 81))
d.text((x0 + pad + 14, y0 + 248), "당신은 어느 쪽?", font=font(18, 700), fill=wine)

py = y0 + 330
d.rounded_rectangle([x0 + pad, py, x1 - pad, py + 48], radius=999, fill=wine)
d.text((x0 + pad + 20, py + 11), "A: 한 통장에 모은다", font=font(20, 700), fill=(255, 255, 255))
py2 = y0 + 390
d.rounded_rectangle([x0 + pad, py2, x1 - pad, py2 + 48], radius=999, fill=(180, 83, 9))
d.text((x0 + pad + 20, py2 + 11), "B: 각자 관리한다", font=font(20, 700), fill=(255, 255, 255))

d.text((x0 + pad, y0 + 462), "표는 이 기기에만 쌓입니다", font=font(17, 500), fill=sub)

img.save(OUT, "PNG", optimize=True)
print("saved", OUT, img.size)
