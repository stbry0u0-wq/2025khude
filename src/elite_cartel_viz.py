"""
학벌 카르텔 시각화 (논문 2-1-(1)(2), 그래프 1~4)

1) Top10 막대그래프  : 집계 CSV(data/committee_chair_top10.csv 등)만으로 실행 가능
2) 대학 x 직책 히트맵 : 인물 단위 원자료 CSV가 필요 (data/template_people.csv 형식)

실행 예:
  python src/elite_cartel_viz.py                         # Top10 막대 + 집중도 계산
  python src/elite_cartel_viz.py --people my_people.csv  # 히트맵까지
"""
import argparse

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

from common import DATA, OUT

TOTALS = {"committee": 424, "executive": 613}   # 논문 기준 전체 인원
TITLES = {"committee": "역대 상임위원장 학사 출신 Top 10",
          "executive": "행정부 주요 인사 학사 출신 Top 10"}


def top10_bar(kind: str):
    df = pd.read_csv(DATA / f"{'committee_chair' if kind == 'committee' else 'executive'}_top10.csv")
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.barplot(data=df, y="university", x="count", hue="university",
                palette="Reds_r", legend=False, ax=ax)
    for i, v in enumerate(df["count"]):
        ax.text(v + 1, i, str(v), va="center")
    ax.set_title(TITLES[kind]); ax.set_xlabel("인원수"); ax.set_ylabel("대학명")
    fig.tight_layout(); fig.savefig(OUT / f"top10_{kind}.png", dpi=150); plt.close(fig)

    sky = df.set_index("university").loc[["서울대", "연세대", "고려대"], "count"].sum()
    snu = df.set_index("university").loc["서울대", "count"]
    total = TOTALS[kind]
    print(f"[{kind}] 서울대 {snu}명 ({snu/total:.0%}) / SKY {sky}명 ({sky/total:.0%}) / 전체 {total}명")


def heatmap(people_csv: str, kind: str, top_n: int = 10):
    df = pd.read_csv(people_csv).dropna(subset=["bachelor_university"])
    top = df["bachelor_university"].value_counts().head(top_n).index
    pivot = (df[df["bachelor_university"].isin(top)]
             .pivot_table(index="bachelor_university", columns="position",
                          values="name", aggfunc="count", fill_value=0)
             .loc[top])
    fig, ax = plt.subplots(figsize=(max(12, len(pivot.columns) * 0.6), 7))
    sns.heatmap(pivot, cmap="Reds", annot=True, fmt="d", linewidths=.5, ax=ax)
    ax.set_xlabel("직책"); ax.set_ylabel("출신 대학(학사)")
    ax.set_title(f"출신 대학별 {'상임위원장' if kind == 'committee' else '행정부 주요 인사'} 직책 분포")
    fig.tight_layout(); fig.savefig(OUT / f"heatmap_{kind}.png", dpi=150); plt.close(fig)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--people", help="인물 단위 CSV (name, term_or_government, position, bachelor_university)")
    p.add_argument("--kind", choices=["committee", "executive"], default="committee")
    a = p.parse_args()
    for k in ("committee", "executive"):
        top10_bar(k)
    if a.people:
        heatmap(a.people, a.kind)
