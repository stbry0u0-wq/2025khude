# 한국 대학의 민낯과 훼손된 민주주의
### 엘리트주의와 민주주의 공론장 상실에 대한 비판적 고찰

![award](https://img.shields.io/badge/🏅_장려상-2025_경희대_정경대학_연합_학술제-c0392b)
![python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![gemini](https://img.shields.io/badge/Gemini_API-text_classification-4285F4?logo=google&logoColor=white)

> **경희대학교 2025학년도 제1회 정경대학 연합 학술제 장려상 수상작**
> 김보현 · 김윤영 · 최규진 · 최문경 (경희대학교 미디어학과)

📖 **논문 전문 웹페이지:** 이 저장소의 GitHub Pages 주소에서 그림·표·각주를 포함한 전문을 읽을 수 있습니다 ([`index.html`](./index.html)).

📄 **논문 원문 PDF:** [`paper.pdf`](./paper.pdf)

---

## 📌 연구 개요

2024년 12월 3일 비상계엄 사태에 깊이 관여한 고위 정치인·법조인·군 수뇌부의 상당수가 **서울대 법학과, 육군사관학교 등 소수 명문 교육기관 출신**이었다는 사실에서 출발했습니다.

이 연구는 **"한국의 대학은 민주주의를 지탱하는 공론장인가, 엘리트 권력의 재생산 통로인가?"** 를 질문하고, 이를 데이터와 인터뷰로 검증합니다.

| 축 | 질문 | 방법 |
|---|---|---|
| **① 엘리트 카르텔** | 입법·행정·사법 권력은 특정 학벌에 집중되어 있는가? | 위키백과 크롤링 + 수작업 검증, 막대그래프·히트맵, **로렌츠 곡선·지니계수** |
| **② 외부 구조** | 대학은 자본·국가 권력에 어떻게 종속되어 왔는가? | 사례 연구 (중앙대 구조조정, 대학평가, 대구대 사회학과 폐과, 서울대 마르크스경제학 폐강, R&D 예산 삭감) |
| **③ 내부 구조** | 교양교육은 실제로 '공론장'으로 작동하는가? | **Gemini API 기반 강의계획서 307개 텍스트 분류**, 대학생 설문(92명), 교수 심층 인터뷰(3명) |
| **④ 대안** | 무엇을 바꿔야 하는가? | '서울대 10개 만들기' 제안자 김종영 교수 서면 인터뷰, 교양교육 개선안 |

이론적 틀로는 **부르디외의 자본 이론**(경제·문화·사회자본과 장(field))과 **하버마스의 공론장 이론**을 사용했습니다.

---

## 🔍 주요 결과

### 1. 입법부·행정부: 서울대 중심의 '전면적 포진'

제13~22대 국회 상임위원장 **424명**, 노태우~윤석열 정부 국무총리·장관 **613명**의 학사 출신 대학을 수집했습니다.

| 집단 | 서울대 | SKY 합계 |
|---|---|---|
| 국회 상임위원장 (424명) | 133명 (31%) | **49%** |
| 행정부 총리·장관 (613명) | 321명 (52%) | **69%** |

<p align="center">
  <img src="assets/figures/fig01_committee_chair_top10.png" width="70%" alt="<그래프1> 역대 상임위원장 출신 대학 순위(상위 10개교, 학사 기준)">
  <br><sub>&lt;그래프1&gt; 역대 상임위원장 출신 대학 순위(상위 10개교, 학사 기준)</sub>
</p>

<p align="center">
  <img src="assets/figures/fig02_committee_chair_heatmap.png" width="85%" alt="<그래프2> 출신 대학별 역대 상임위원장 직책 분포도(학사 기준)">
  <br><sub>&lt;그래프2&gt; 출신 대학별 역대 상임위원장 직책 분포도(학사 기준)</sub>
</p>

히트맵 분석 결과, 특정 대학이 **특정 직책을 독점**하기보다는 **서울대 출신이 모든 직책에 고르게 퍼져 있는** 구조가 확인되었습니다.

<p align="center">
  <img src="assets/figures/fig03_executive_top10.png" width="70%" alt="<그래프3> 행정부 주요 인사 출신 대학 순위(상위 10개교, 학사 기준)">
  <br><sub>&lt;그래프3&gt; 행정부 주요 인사 출신 대학 순위(상위 10개교, 학사 기준)</sub>
</p>

<p align="center">
  <img src="assets/figures/fig04_executive_heatmap.png" width="85%" alt="<그래프4> 출신 대학별 행정부 주요 인사 직책 분포">
  <br><sub>&lt;그래프4&gt; 출신 대학별 행정부 주요 인사 직책 분포</sub>
</p>

국회 동의 없이 임명되는 장관직의 SKY 집중도(69%)가 본회의 선거를 거치는 상임위원장(49%)보다 **20%p 높습니다**.

### 2. 사법부 진입로: 로스쿨 합격자의 학벌 집중

2025년 변호사시험 합격률 1위인 **서울대 로스쿨(86.71%)** 과 지방거점국립대 중 1위인 **강원대 로스쿨(49.33%)** 을 비교했습니다.

<p align="center">
  <img src="assets/figures/tab01_bar_exam_pass_rate_2025.png" width="45%" alt="<표1> 2025년 변호사시험 법학전문대학원 합격자 대학 순위">
  <br><sub>&lt;표1&gt; 2025년 변호사시험 법학전문대학원 합격자 대학 순위</sub>
</p>

<p align="center">
  <img src="assets/figures/fig05_snu_lawschool_origin.png" width="70%" alt="<그래프5> 서울대 로스쿨 합격자 출신 대학 분포(2개년)">
  <br><sub>&lt;그래프5&gt; 서울대 로스쿨 합격자 출신 대학 분포(2개년)</sub>
</p>

<p align="center">
  <img src="assets/figures/fig06_kangwon_lawschool_origin.png" width="70%" alt="<그래프6> 강원대 로스쿨 합격자 출신 대학 분포(2개년)">
  <br><sub>&lt;그래프6&gt; 강원대 로스쿨 합격자 출신 대학 분포(2개년)</sub>
</p>

출신 대학 분포의 불평등을 **로렌츠 곡선과 지니계수**로 측정했습니다.

<p align="center">
  <img src="assets/figures/fig07_snu_lorenz.png" width="48%" alt="그래프7">
  <img src="assets/figures/fig08_kangwon_lorenz.png" width="48%" alt="그래프8">
  <br><sub>&lt;그래프7&gt; 서울대 로스쿨 합격자 출신 대학 분포 &nbsp;&nbsp;|&nbsp;&nbsp; &lt;그래프8&gt; 강원대 로스쿨 합격자 출신 대학 분포</sub>
</p>

| | 서울대 로스쿨 | 강원대 로스쿨 |
|---|---|---|
| 합격자 수 | 308명 | 85명 |
| 자교 출신 비율 | **66.2%** | 3.5% |
| **지니계수** | **0.740** | **0.517** |

> 지니계수 0.4 이상은 일반적으로 '상당히 불평등한 분배'로 봅니다.

<p align="center">
  <img src="assets/figures/fig09_snu_lawschool_trend.png" width="85%" alt="<그래프9> 연도별 서울대 로스쿨 합격자 출신 대학 추이">
  <br><sub>&lt;그래프9&gt; 연도별 서울대 로스쿨 합격자 출신 대학 추이</sub>
</p>

<p align="center">
  <img src="assets/figures/fig10_snu_self_ratio_trend.png" width="65%" alt="<그래프10> 연도별 서울대 로스쿨 자대 출신 합격자 비율 추이">
  <br><sub>&lt;그래프10&gt; 연도별 서울대 로스쿨 자대 출신 합격자 비율 추이</sub>
</p>

정보공개청구로 확보한 **2016–2025년** 자료에서, 서울대 로스쿨 자교 출신 비율은 매년 **약 65%** 로 법정 기준선(법학전문대학원법 제26조 제3항, 자교 출신 2/3 이하)에 거의 붙어 있었습니다.

### 3. 외부 구조: R&D 예산 삭감

<그래프11> 연도별 전체 R&D 예산은 언론 보도 그래픽(자료: KISTEP·과학기술정보통신부)을 인용한 것이라 저장소에는 싣지 않았습니다. 원문은 [`paper.pdf`](./paper.pdf) 22쪽에서 볼 수 있습니다.

### 4. 교양교육: 목표는 '비판적 사고', 운영은 '일방향 강의'

경희대 후마니타스칼리지 교양과목 강의계획서 **307개**(2025학년도)의 '수업 목표'를 **Gemini API**로 요약·키워드 추출하여 4개 영역으로 분류(303개 성공)했습니다.

<p align="center">
  <img src="assets/figures/tab02_domain_definition.png" width="85%" alt="<표2> 교양 과목 ‘수업 목표’ 텍스트 분석에 사용된 영역 정의 및 구분 기준">
  <br><sub>&lt;표2&gt; 교양 과목 ‘수업 목표’ 텍스트 분석에 사용된 영역 정의 및 구분 기준</sub>
</p>

<p align="center">
  <img src="assets/figures/eq01_domain_index.png" width="38%" alt="수식1">
  <img src="assets/figures/tab03_domain_index.png" width="38%" alt="표3">
  <br><sub>&lt;수식1&gt; 영역지수 계산법 &nbsp;&nbsp;|&nbsp;&nbsp; &lt;표3&gt; 산출된 영역 지수</sub>
</p>

그런데 강의계획서의 '수업 유형'과 '수업 방식'을 함께 보면 **목표와 운영 사이의 괴리**가 드러납니다.

| 영역 | 이론 100% 강의 | 평균 이론 비율 | 상호작용 요소* 없는 강의 |
|---|---|---|---|
| 비판적 사고 및 통찰 (134개) | 68개 (50.7%) | 79.6% | 37개 (**27%**) |
| 시민의식 및 공론장 (39개) | 21개 (53.8%) | **81.8%** | 10개 (**26%**) |

<sub>* 상호작용 요소: 토의/토론, 팀활동 및 발표, 개별발표, PBL/CBL</sub>

### 5. 대학생 설문 & 교수 인터뷰

응답자 **92명** 중 **98%** 가 "전공 외 다양한 교양 수업이 필요하다"고 답했습니다.

<p align="center">
  <img src="assets/figures/fig12_survey_best_topic.png" width="65%" alt="<그래프12> 가장 만족스러웠던 교양수업 주제(상위 5개)">
  <br><sub>&lt;그래프12&gt; 가장 만족스러웠던 교양수업 주제(상위 5개)</sub>
</p>

<p align="center">
  <img src="assets/figures/fig13_survey_satisfaction_reason.png" width="65%" alt="<그래프13> 해당 교양수업이 만족스러웠던 이유(상위 5개)">
  <br><sub>&lt;그래프13&gt; 해당 교양수업이 만족스러웠던 이유(상위 5개)</sub>
</p>

<p align="center">
  <img src="assets/figures/fig14_survey_need_reason.png" width="65%" alt="<그래프14> 전공 외의 다양한 교양 수업이 필요하다고 생각하는 이유(상위 5개)">
  <br><sub>&lt;그래프14&gt; 전공 외의 다양한 교양 수업이 필요하다고 생각하는 이유(상위 5개)</sub>
</p>

후마니타스칼리지 교수 3명과의 반구조화 심층 인터뷰에서는 다음과 같은 **구조적 장애물**이 공통적으로 지목되었습니다.
- 대학의 '스펙화'와 교양의 **졸업 요건 수단화**
- 솔직한 소통을 가로막는 **상대평가·강의평가 제도**
- 60~70명 규모, 75분 단위로 쪼개진 **대형 강의 구조**
- **AI 사용**으로 인한 사유 과정의 생략과 표절 개념의 희미화

→ 하버마스의 관점에서, 대학 강의실은 외형만 공론장일 뿐 실제로는 **'기울어진 공론장'** 으로 변질되었다고 진단했습니다.

---

## 💡 제언

**외부 구조: '서울대 10개 만들기'**
캘리포니아 대학체제(UC)를 모델로 지방거점국립대 9곳을 서울대 수준으로 육성하여 학벌의 병목을 완화하는 방안을 검토했습니다. 제안자인 김종영 교수(경희대 사회학과)와 서면 인터뷰를 진행했습니다.

**내부 구조: 교양교육을 통한 공론장 회복**
1. 교양수업 **절대평가** 도입
2. **소규모 토론 중심** 수업 확대, 상호작용과 다름의 수용을 통한 시민성 교육
3. 대학주보·세미나 등 **학내 공론장** 재활성화
4. 생태·돌봄·젠더·인권·SDGs 등 **다양하고 포용적인 교양과목** 확충
5. 학생 과목 개설 청원제, 교수·강사·학생 협의체 등 **의사결정 구조의 민주화**
6. 서술형 문항을 포함한 **강의평가 제도 개편**

---

## 🗂 저장소 구조

```
.
├── README.md
├── index.html                        # GitHub Pages 웹페이지 (논문 전문)
├── .nojekyll                         # Pages가 index.html을 그대로 쓰도록 설정
├── paper.pdf                         # 논문 원문 PDF
├── requirements.txt
├── assets/figures/                   # 논문 수록 그래프·표
├── notebooks/
│   └── gemini_syllabus_analysis.ipynb  # 원본 분석 노트북 (Gemini 분류 → 영역지수 → 수업유형/방법)
├── data/
│   ├── committee_chair_top10.csv     # 그래프1 집계
│   ├── executive_top10.csv           # 그래프3 집계
│   ├── lawschool_snu_origin.csv      # 그래프5 (2024–2025, 308명)
│   ├── lawschool_kangwon_origin.csv  # 그래프6 (2024–2025)
│   ├── snu_lawschool_self_ratio.csv  # 그래프10 (정보공개청구, 2016–2025)
│   ├── domain_index_result.csv       # 표3
│   ├── survey_results.csv            # 그래프12–14
│   ├── template_people.csv           # 인물 원자료 입력 형식
│   └── template_syllabus.csv         # 강의계획서 원자료 입력 형식
└── src/
    ├── crawl_wikipedia_education.py  # 위키백과 학력 크롤러
    ├── elite_cartel_viz.py           # Top10 막대그래프 + 대학×직책 히트맵
    ├── lorenz_gini.py                # 로렌츠 곡선 & 지니계수
    ├── lawschool_and_survey_viz.py   # 로스쿨·설문 그래프
    ├── syllabus_classify_gemini.py   # Gemini 기반 수업목표 4영역 분류
    ├── syllabus_analysis.py          # 영역지수 & 수업유형/방식 분석
    └── common.py                     # 한글 폰트·경로 설정
```

## 🌐 웹페이지 발행 (GitHub Pages)

저장소 **Settings → Pages**에서 Source를 `Deploy from a branch`, Branch를 `main` / `(root)`로 지정하면 `index.html`이 첫 화면으로 발행됩니다. 목차·각주·그림이 포함된 논문 전문 페이지이며, 모바일 화면에도 맞춰져 있습니다.

## ▶️ 실행 방법

> 💡 강의계획서 분석의 **원본 코드**는 [`notebooks/gemini_syllabus_analysis.ipynb`](./notebooks/gemini_syllabus_analysis.ipynb)입니다. **본인의 Gemini API 키**([발급](https://aistudio.google.com/apikey))가 필요합니다. Colab 왼쪽 🔑(보안 비밀) 메뉴에 `GOOGLE_API_KEY`로 등록하거나, '인증하기' 셀 실행 시 나오는 입력창에 붙여넣으세요(입력값은 화면과 파일에 남지 않습니다). `src/`의 스크립트는 같은 분석을 로컬에서 재실행할 수 있게 정리한 버전입니다.

```bash
pip install -r requirements.txt

# 1) 로렌츠 곡선 & 지니계수 (논문 값 그대로 재현)
python src/lorenz_gini.py
# 서울대 로스쿨 ... Gini = 0.740 (원값 0.7396103896103896)
# 강원대 로스쿨 ... Gini = 0.517 (원값 0.5168539325842697)

# 2) 학벌 카르텔 Top10 그래프 (+ 원자료가 있으면 히트맵)
python src/elite_cartel_viz.py
python src/elite_cartel_viz.py --people my_people.csv --kind committee

# 3) 로스쿨 / 설문 그래프
python src/lawschool_and_survey_viz.py

# 4) 위키백과 학력 수집 (원자료 구축용)
python src/crawl_wikipedia_education.py names.csv -o people_education.csv

# 5) 강의계획서 분류 → 영역지수 분석
export GOOGLE_API_KEY=본인의_API_키   # 미설정 시 실행할 때 입력창이 뜹니다
python src/syllabus_classify_gemini.py my_syllabus.csv -o syllabus_classified.csv
python src/syllabus_analysis.py syllabus_classified.csv
```

결과 이미지는 `outputs/` 폴더에 저장됩니다.

## 📊 데이터 출처

| 데이터 | 출처 |
|---|---|
| 국회 상임위원장 명단 (13~22대) | 국회의정자료집 |
| 인물별 학력 | 위키백과 크롤링 + 수작업 검증 |
| 2025 변호사시험 로스쿨별 합격률 | 법무부 공개 통계 |
| 서울대 로스쿨 출신 대학별 최종 합격자 (2016–2025) | 서울대학교 **정보공개청구** |
| 경희대 교양과목 강의계획서 307개 | 경희대학교 포털 종합강의시간표 (2025학년도 1–2학기) |
| 대학생 인식 설문 (N=92) | 연구팀 자체 조사 (2025.09.24–10.13) |
| 교수 심층 인터뷰 (3명) | 연구팀 대면 인터뷰 (2025.10) |

> `data/`의 CSV는 논문에 수록된 그래프·표의 **집계값**을 옮긴 것입니다. 인물 단위·강의계획서 단위 원자료는 `template_*.csv` 형식에 맞춰 넣으면 같은 코드로 다시 분석할 수 있습니다.
> 강원대 로스쿨 분포는 합격자 85명 기준 비율로 표기했으며, 출신 대학 범주별 합계는 89건입니다(지니계수는 범주별 건수로 계산).

## 📚 주요 참고문헌

- Bourdieu, P. (1986). *The Forms of Capital.*
- Habermas, J. *공론장의 구조변동*
- 김종영 (2016). 한국 대학은 민주주의의 적이다. 『대학: 담론과 쟁점』
- 김종영 (2025). 엘리트 대학과 병목사회. 『경제와사회』 145
- 조상식 (2016). 신자유주의시대 대학과 '포스트' 신자유주의 대학정책
- 박홍원 (2005). 미디어와 민주주의. 『지역과 커뮤니케이션』

전체 참고문헌은 [`paper.pdf`](./paper.pdf) 46–48쪽을 참고하세요.

---

<p align="center"><sub>© 2025 김보현 · 김윤영 · 최규진 · 최문경, Kyung Hee University Dept. of Media</sub></p>
