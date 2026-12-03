"""
로스쿨 출신 대학 분포(그래프 5·6), 서울대 로스쿨 자교 출신 비율 추이(그래프 10),
대학생 설문(그래프 12~14) 시각화

실행:  python src/lawschool_and_survey_viz.py   -> outputs/*.png
"""
import pandas as pd
import matplotlib.pyplot as plt

from common import DATA, OUT


def origin_bar(csv, title, fname, denom=None):
    df = pd.read_csv(DATA / csv)
    denom = denom or df["count"].sum()
    pct = df["count"] / denom * 100
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.bar(df["university"], pct, color="skyblue")
    for i, v in enumerate(pct):
        ax.text(i, v + 0.8, f"{v:.1f}%", ha="center")
    ax.set_title(title); ax.set_xlabel("출신 대학"); ax.set_ylabel("합격자 비율(%)")
    plt.xticks(rotation=45)
    fig.tight_layout(); fig.savefig(OUT / fname, dpi=150); plt.close(fig)


def self_ratio_line():
    df = pd.read_csv(DATA / "snu_lawschool_self_ratio.csv")
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(df["year"], df["self_ratio_pct"], "o-", color="red", lw=2)
    for x, y in zip(df["year"], df["self_ratio_pct"]):
        ax.text(x, y + 1.5, f"{y:.1f}%", ha="center")
    ax.axhline(100 * 2 / 3, ls=":", color="gray")
    ax.text(df["year"].max(), 100 * 2 / 3 - 6, "법정 상한(자교 출신 2/3)", color="gray", ha="right")
    ax.set_ylim(0, 100); ax.set_xticks(df["year"])
    ax.set_title("연도별 서울대 로스쿨 자대 출신 합격자 비율 추이")
    ax.set_xlabel("연도"); ax.set_ylabel("비율 (%)")
    fig.tight_layout(); fig.savefig(OUT / "snu_self_ratio_trend.png", dpi=150); plt.close(fig)


def survey_bars():
    df = pd.read_csv(DATA / "survey_results.csv")
    titles = {"best_topic": "가장 만족스러웠던 교양수업 주제(상위 5개)",
              "satisfaction_reason": "해당 교양수업이 만족스러웠던 이유(상위 5개)",
              "need_reason": "전공 외 다양한 교양 수업이 필요한 이유(상위 5개)"}
    for q, t in titles.items():
        sub = df[df["question"] == q]
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.bar(sub["item"], sub["pct"], color="skyblue")
        for i, v in enumerate(sub["pct"]):
            ax.text(i, v + 0.8, f"{v}%", ha="center")
        ax.set_title(t); ax.set_ylabel("비율(%)")
        fig.tight_layout(); fig.savefig(OUT / f"survey_{q}.png", dpi=150); plt.close(fig)


if __name__ == "__main__":
    origin_bar("lawschool_snu_origin.csv", "2개년 서울대 로스쿨 합격자 출신 대학 분포", "origin_snu.png")
    # 강원대: 논문은 합격자 85명을 분모로 비율을 표기 (범주 합계 89건, 복수 기재 추정)
    origin_bar("lawschool_kangwon_origin.csv", "2개년 강원대 로스쿨 합격자 출신 대학 분포", "origin_kangwon.png", denom=85)
    self_ratio_line()
    survey_bars()
    print("saved ->", OUT)
