"""
위키백과(한국어) 인물 문서에서 학력 정보를 수집하는 크롤러 (논문 2-1-(1)(2) 데이터 수집 단계)

입력  : 이름 목록 CSV (최소 'name' 열. 동명이인 구분용 'wiki_title' 열이 있으면 우선 사용)
출력  : name, wiki_title, education_raw, bachelor_university_guess 열이 추가된 CSV

실행:
  python src/crawl_wikipedia_education.py names.csv -o people_education.csv

⚠️ 논문에서도 크롤링 결과를 '직접 검증'으로 보완했습니다.
   - 동명이인, 학력 미기재, 표기 차이(서울대학교/서울대 등)는 반드시 수작업 확인하세요.
   - 위키백과 서버 부담을 줄이기 위해 요청 사이에 지연을 둡니다.
"""
import argparse
import re
import time

import pandas as pd
import requests
from bs4 import BeautifulSoup

API = "https://ko.wikipedia.org/w/api.php"
HEADERS = {"User-Agent": "KHU-elite-cartel-research/1.0 (academic use)"}

# 표기 통일 (필요 시 추가)
NORMALIZE = {
    "서울대학교": "서울대", "연세대학교": "연세대", "고려대학교": "고려대",
    "성균관대학교": "성균관대", "한양대학교": "한양대", "중앙대학교": "중앙대",
    "건국대학교": "건국대", "동국대학교": "동국대", "영남대학교": "영남대",
    "이화여자대학교": "이화여대", "경북대학교": "경북대", "부산대학교": "부산대",
    "육군사관학교": "육군사관학교", "경희대학교": "경희대", "서강대학교": "서강대",
}
UNIV_PATTERN = re.compile(r"([가-힣A-Za-z]+(?:대학교|사관학교|대학))")


def fetch_html(title: str) -> str | None:
    params = {"action": "parse", "page": title, "prop": "text",
              "format": "json", "redirects": 1}
    r = requests.get(API, params=params, headers=HEADERS, timeout=15)
    data = r.json()
    if "error" in data:
        return None
    return data["parse"]["text"]["*"]


def extract_education(html: str) -> str:
    soup = BeautifulSoup(html, "html.parser")
    box = soup.select_one("table.infobox")
    if box:
        for row in box.select("tr"):
            th = row.find("th")
            if th and "학력" in th.get_text():
                td = row.find("td")
                if td:
                    return td.get_text(" ", strip=True)
    # 인포박스가 없으면 '학력' 섹션 첫 목록 사용
    for h in soup.find_all(["h2", "h3"]):
        if "학력" in h.get_text():
            ul = h.find_next("ul")
            if ul:
                return ul.get_text(" ", strip=True)
    return ""


def guess_bachelor(education: str) -> str:
    """학력 문자열에서 첫 번째로 등장하는 대학(대부분 학사)을 추정"""
    for m in UNIV_PATTERN.findall(education):
        if "대학원" in m:
            continue
        return NORMALIZE.get(m, m)
    return ""


def main():
    p = argparse.ArgumentParser()
    p.add_argument("names_csv")
    p.add_argument("-o", "--out", default="people_education.csv")
    p.add_argument("--delay", type=float, default=1.0)
    a = p.parse_args()

    df = pd.read_csv(a.names_csv)
    rows = []
    for _, r in df.iterrows():
        title = r.get("wiki_title") if "wiki_title" in df.columns and pd.notna(r.get("wiki_title")) else r["name"]
        try:
            html = fetch_html(title)
            edu = extract_education(html) if html else ""
        except Exception as e:  # noqa: BLE001
            print(f"[error] {title}: {e}")
            edu = ""
        rows.append({**r.to_dict(), "wiki_title": title,
                     "education_raw": edu, "bachelor_university_guess": guess_bachelor(edu)})
        print(f"{title:>10} -> {rows[-1]['bachelor_university_guess'] or '(확인 불가)'}")
        time.sleep(a.delay)

    pd.DataFrame(rows).to_csv(a.out, index=False, encoding="utf-8-sig")
    print(f"saved: {a.out}")


if __name__ == "__main__":
    main()
