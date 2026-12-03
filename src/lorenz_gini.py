"""
로스쿨 합격자 출신 대학 분포의 로렌츠 곡선 & 지니계수 (논문 2-1-(3), 그래프 7·8)

실행:  python src/lorenz_gini.py
결과:  서울대 0.7396103896103896 / 강원대 0.5168539325842697  (논문 값과 동일)

※ 출신 대학별 '인원 수'를 오름차순 정렬한 뒤, 대학 단위(x축)로 누적 비율을 계산합니다.
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from common import DATA, OUT


def gini(counts) -> float:
    """G = Σ (2i - n - 1)·x_i / (n · Σx),  x 오름차순 정렬"""
    x = np.sort(np.asarray(counts, dtype=float))
    n = len(x)
    i = np.arange(1, n + 1)
    return float(((2 * i - n - 1) * x).sum() / (n * x.sum()))


def lorenz_points(counts):
    x = np.sort(np.asarray(counts, dtype=float))
    n = len(x)
    cum_univ = np.arange(1, n + 1) / n          # 누적 대학 비율
    cum_pass = np.cumsum(x) / x.sum()           # 누적 합격자 비율
    return cum_univ, cum_pass


def plot_lorenz(counts, title, path):
    cx, cy = lorenz_points(counts)
    fig, ax = plt.subplots(figsize=(8, 6))
    ax.plot(cx, cy, marker="o", color="skyblue", label="로렌츠 곡선")
    ax.plot([0, 1], [0, 1], "r--", label="균등분포선")
    ax.set_xlabel("누적 대학 비율")
    ax.set_ylabel("누적 합격자 비율")
    ax.set_title(title)
    ax.legend()
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def main():
    targets = {
        "서울대": DATA / "lawschool_snu_origin.csv",
        "강원대": DATA / "lawschool_kangwon_origin.csv",
    }
    for name, csv in targets.items():
        df = pd.read_csv(csv)
        g = gini(df["count"])
        print(f"{name} 로스쿨  합격자 {df['count'].sum():>3}명 / 출신 대학 범주 {len(df):>2}개  ->  Gini = {g:.3f}  (원값 {g})")
        plot_lorenz(df["count"], f"{name} 로스쿨 합격자 출신 대학 분포",
                    OUT / f"lorenz_{'snu' if name == '서울대' else 'kangwon'}.png")

        top3 = df.sort_values("count", ascending=False).head(3)["count"].sum()
        print(f"   상위 3개 범주 비중: {top3 / df['count'].sum():.1%}")


if __name__ == "__main__":
    main()
