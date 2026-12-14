# -*- coding: utf-8 -*-
"""라이브 검증 — 390px 모바일에서 105개 로드·투표·다음·딥링크·정적 파일 확인 + 스크린샷

    LD_LIBRARY_PATH=/workspace/lib/usr/lib/x86_64-linux-gnu python3 tools/live_check.py
"""
import pathlib
import urllib.request

from playwright.sync_api import sync_playwright

URL = "https://marriage-debate.pages.dev/"
DL = pathlib.Path("/workspace/downloads")


UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"


def http_status(path):
    req = urllib.request.Request(URL + path, method="GET", headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            return r.status, len(r.read())
    except Exception as e:  # noqa: BLE001
        return "ERR", str(e)[:60]


def main():
    ok = True
    for p in ["", "ads.txt", "robots.txt", "sitemap.xml", "privacy/", "terms/", "og.png"]:
        code, size = http_status(p)
        print("/%s -> %s (%s)" % (p, code, size))
        if code != 200:
            ok = False
    ads = urllib.request.urlopen(
        urllib.request.Request(URL + "ads.txt", headers={"User-Agent": UA}), timeout=25
    ).read().decode().strip()
    print("ads.txt:", ads)
    if ads != "google.com, pub-1889583966867923, DIRECT, f08c47fec0942fa0":
        print("FAIL ads.txt body"); ok = False

    with sync_playwright() as p:
        browser = p.chromium.launch(args=["--no-sandbox"])
        page = browser.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True, has_touch=True)
        errs = []
        page.on("pageerror", lambda e: errs.append(str(e)))
        page.goto(URL, wait_until="networkidle")
        page.wait_for_timeout(2600)
        print("title:", page.title())
        total = page.evaluate("window.SNACK.items.length")
        print("items:", total)
        if total != 105:
            print("FAIL count"); ok = False
        print("counter:", page.locator("#counter").inner_text())
        ov = page.evaluate("document.documentElement.scrollWidth - window.innerWidth")
        print("h-overflow:", ov)
        if ov > 1:
            print("FAIL overflow"); ok = False
        print("beacon:", page.evaluate("!!document.querySelector('script[src*=cloudflareinsights]')"))
        print("ad status:", page.evaluate("Array.from(document.querySelectorAll('ins.adsbygoogle')).map(i=>i.getAttribute('data-ad-status'))"))

        # 투표
        page.locator("#voteA").click()
        page.locator("#voteB").click()
        page.wait_for_timeout(200)
        print("votes:", page.locator("#numA").inner_text(), page.locator("#numB").inner_text())
        if page.locator("#numA").inner_text() != "1":
            print("FAIL vote"); ok = False
        keys = page.evaluate("Object.keys(localStorage)")
        print("keys:", keys)
        if not any(k.startswith("ap_marriage_debate_") for k in keys):
            print("FAIL storage"); ok = False

        # 다음 5회 → 6/105
        for _ in range(5):
            page.locator("#next").click()
            page.wait_for_timeout(90)
        print("after next x5:", page.locator("#counter").inner_text())
        if page.locator("#counter").inner_text().split("/")[0].strip() != "6":
            print("FAIL next"); ok = False

        # 셔플 큐 중복 확인: 전체를 끝까지 넘기며 고유 사연 수 세기
        page.goto(URL, wait_until="networkidle")
        page.wait_for_timeout(1500)
        page.evaluate("localStorage.clear()")
        page.reload(wait_until="networkidle")
        page.wait_for_timeout(1500)
        seen = []
        for i in range(106):
            seen.append(page.evaluate("document.getElementById('qtitle').textContent"))
            if page.locator("#next").is_disabled():
                break
            page.locator("#next").click()
            page.wait_for_timeout(25)
        uniq = len(set(seen))
        print("walked:", len(seen), "unique titles:", uniq, "last:", page.locator("#counter").inner_text())
        if uniq != 105:
            print("FAIL shuffle uniqueness"); ok = False

        # 스크린샷 (모바일, 상단 고정 해제 후 전체)
        page.goto(URL, wait_until="networkidle")
        page.wait_for_timeout(2600)
        page.screenshot(path=str(DL / "marriage-debate-live-mobile-2026-12-14-top.png"))
        page.add_style_tag(content=".topbar{position:static!important}")
        page.screenshot(path=str(DL / "marriage-debate-live-mobile-2026-12-14.png"), full_page=True)

        # 딥링크
        page.goto(URL + "?q=family-09", wait_until="networkidle")
        page.wait_for_timeout(2600)
        print("deeplink:", page.locator("#qtitle").inner_text())
        if "간병" not in page.locator("#qtitle").inner_text():
            print("FAIL deeplink"); ok = False
        page.add_style_tag(content=".topbar{position:static!important}")
        page.screenshot(path=str(DL / "marriage-debate-live-deeplink-2026-12-14.png"), full_page=True)

        # 데스크톱
        d = browser.new_page(viewport={"width": 1280, "height": 900})
        d.goto(URL, wait_until="networkidle")
        d.wait_for_timeout(2000)
        d.screenshot(path=str(DL / "marriage-debate-live-desktop-2026-12-14.png"), full_page=True)

        print("js errors:", [e for e in errs if "adsbygoogle" not in e][:5])
        browser.close()
    print("RESULT:", "PASS" if ok else "FAIL")
    raise SystemExit(0 if ok else 1)


if __name__ == "__main__":
    main()
