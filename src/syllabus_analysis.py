"""
교양과목 영역지수 & 수업유형/수업방식 분석 (논문 2-4-(2), 수식1·표3)
원본 분석: notebooks/gemini_syllabus_analysis.ipynb

영역지수 = Σ_i (빈도_{i,영역} × 학점_i) / Σ 학점
  - 분모는 분류에 실패한 과목까지 포함한 '전체 과목'의 학점 합계입니다 (논문: 874학점).

실행:
  python src/syllabus_analysis.py                          # 논문 결과표(표3) 출력
  python src/syllabus_analysis.py classified.xlsx          # 분류 결과로 직접 계산

입력 파일 열 (노트북 결과와 동일):
  topic, 이수학점, 수업 유형("이론강의 80%, 실험/실습 20%" 형식), 수업 방법("토의/토론, 이론강의" 형식)
"""
import re
import sys

import pandas as pd

from common import DATA

# 학습자 간 상호작용 요소 (논문 기준). 강의계획서 표기는 '팀활동 및 발표'(띄어쓰기 없음)입니다.
INTERACTIVE = ["토의/토론", "팀활동 및 발표", "개별발표", "PBL"]


def theory_ratio(type_str) -> int:
    m = re.search(r"이론강의\s*(\d+)%", str(type_str))
    return int(m.group(1)) if m else 0


def has_interaction(methods) -> bool:
    return any(k in str(methods) for k in INTERACTIVE)


def domain_index(df: pd.DataFrame) -> pd.DataFrame:
    credits = pd.to_numeric(df["이수학점"], errors="coerce").fillna(0)
    total = credits.sum()                                   # 전체 과목 학점
    out = (df.assign(이수학점=credits).dropna(subset=["topic"])
             .groupby("topic")["이수학점"].agg(["sum", "count"])
             .rename(columns={"sum": "총 학점", "count": "과목 수"}))
    out["영역 지수"] = out["총 학점"] / total
    return out.sort_values("영역 지수", ascending=False)


def operation_check(df: pd.DataFrame, topic: str) -> dict:
    sub = df[df["topic"] == topic]
    r = sub["수업 유형"].apply(theory_ratio).astype(float)
    no_int = ~sub["수업 방법"].apply(has_interaction).astype(bool)
    return {
        "영역": topic, "강의 수": len(sub),
        "이론 100% 강의": int((r == 100).sum()), "이론 100% 비율": f"{(r == 100).mean():.1%}",
        "평균 이론 비율": f"{r.mean():.1f}%",
        "상호작용 요소 없는 강의": int(no_int.sum()), "상호작용 부재 비율": f"{no_int.mean():.0%}",
    }


def main():
    if len(sys.argv) < 2:
        print("[논문 결과: 표3 영역지수]")
        print(pd.read_csv(DATA / "domain_index_result.csv").to_string(index=False))
        return

    path = sys.argv[1]
    df = pd.read_excel(path) if path.endswith((".xlsx", ".xls")) else pd.read_csv(path)
    print(domain_index(df).to_string(), "\n")
    print(pd.DataFrame([operation_check(df, t)
                        for t in ["비판적 사고 및 통찰", "시민의식 및 공론장"]]).to_string(index=False))


if __name__ == "__main__":
    main()
