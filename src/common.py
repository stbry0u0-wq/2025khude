"""공통 유틸: 한글 폰트 설정, 경로."""
from pathlib import Path

import matplotlib
import matplotlib.pyplot as plt
from matplotlib import font_manager

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

_KOREAN_FONTS = [
    "Malgun Gothic",      # Windows
    "AppleGothic",        # macOS
    "NanumGothic",        # Linux / Colab (apt install fonts-nanum)
    "Noto Sans CJK KR",
    "Noto Sans CJK JP",
]


def set_korean_font() -> str | None:
    installed = {f.name for f in font_manager.fontManager.ttflist}
    for name in _KOREAN_FONTS:
        if name in installed:
            matplotlib.rcParams["font.family"] = name
            matplotlib.rcParams["axes.unicode_minus"] = False
            return name
    print("[warn] 한글 폰트를 찾지 못했습니다. 그래프의 한글이 깨질 수 있습니다.")
    return None


set_korean_font()
plt.style.use("ggplot")
