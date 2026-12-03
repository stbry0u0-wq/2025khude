"""
경희대 후마니타스 교양과목 '수업 목표' 텍스트 분류 (논문 2-4-(2)-가, 표2)

Gemini API로 수업 목표를 요약·키워드 추출한 뒤 4개 영역 중 하나로 분류합니다.
  - 실무 능력 및 활용 / 비판적 사고 및 통찰 / 시민의식 및 공론장 / 인문·예술적 감수성

실행 (본인의 Gemini API 키 사용 — 발급: https://aistudio.google.com/apikey):
  pip install google-genai
  export GOOGLE_API_KEY=본인키      # Windows: set GOOGLE_API_KEY=본인키
  python src/syllabus_classify_gemini.py data/template_syllabus.csv -o syllabus_classified.csv
  # 환경 변수를 설정하지 않으면 실행 시 키 입력창이 뜹니다 (화면에 표시되지 않음).

입력 CSV 열: course_name, credits, objective (data/template_syllabus.csv 참고)
"""
import argparse
import json
import os
import time
from getpass import getpass

import pandas as pd

TOPICS = ["실무 능력 및 활용", "비판적 사고 및 통찰", "시민의식 및 공론장", "인문·예술적 감수성"]

PROMPT = """너는 대학 교양과목 강의계획서를 분류하는 연구 보조원이다.
아래 '수업 목표'를 읽고 (1) 한 문장 요약, (2) 핵심 키워드 3~5개, (3) 아래 4개 영역 중 가장 적합한 하나를 고르라.

[영역 정의]
- 실무 능력 및 활용: '구체적 기술' 습득, 데이터 분석, 프로그래밍, 실제 문제 해결 '방법'에 초점. (예: 기술, 분석, 활용, 습득)
- 비판적 사고 및 통찰: 개념적/이론적 이해, '논리력', 자기 성찰, 특정 이론·사상의 심층 탐구에 초점. (예: 철학, 비판, 이론, 성찰)
- 시민의식 및 공론장: 공공의 문제(사회, 윤리, 환경, 정치)에 대한 '토론', 공동체적 '실천', 사회적 책임 의식 함양에 초점. (예: 사회, 윤리, 정치, 논의, 토론, 실천)
- 인문·예술적 감수성: 문학, 미술, 음악, 역사, 문화 예술 작품의 감상/비평, 심미적·정서적 감각 및 문화적 소양 증진에 초점. (예: 문화, 예술, 문학, 작품, 감상)

반드시 JSON 한 개만 출력하라:
{{"summary": "...", "keywords": ["..."], "topic": "<4개 영역 중 하나>"}}

[과목명] {course}
[수업 목표] {objective}
"""


def classify(client, model: str, course: str, objective: str) -> dict:
    resp = client.models.generate_content(
        model=model,
        contents=PROMPT.format(course=course, objective=objective),
        config={"response_mime_type": "application/json", "temperature": 0},
    )
    out = json.loads(resp.text)
    if out.get("topic") not in TOPICS:
        out["topic"] = None   # 분류 실패 (논문: 307개 중 303개 분류 성공)
    return out


def main():
    from google import genai  # pip install google-genai

    p = argparse.ArgumentParser()
    p.add_argument("syllabus_csv")
    p.add_argument("-o", "--out", default="syllabus_classified.csv")
    p.add_argument("--model", default="gemini-2.5-flash")
    p.add_argument("--delay", type=float, default=0.5)
    a = p.parse_args()

    api_key = (os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
               or getpass("본인의 Gemini API 키를 입력하세요: "))
    client = genai.Client(api_key=api_key)
    df = pd.read_csv(a.syllabus_csv)
    results = []
    for _, r in df.iterrows():
        try:
            res = classify(client, a.model, r["course_name"], str(r["objective"]))
        except Exception as e:  # noqa: BLE001
            print(f"[error] {r['course_name']}: {e}")
            res = {"summary": None, "keywords": [], "topic": None}
        results.append(res)
        print(f"{r['course_name']} -> {res['topic']}")
        time.sleep(a.delay)

    df["summary"] = [x["summary"] for x in results]
    df["keywords"] = [", ".join(x.get("keywords") or []) for x in results]
    df["topic"] = [x["topic"] for x in results]
    df.to_csv(a.out, index=False, encoding="utf-8-sig")
    print(f"saved: {a.out}  (분류 성공 {df['topic'].notna().sum()}/{len(df)})")


if __name__ == "__main__":
    main()
