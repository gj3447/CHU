# 선행 개념과의 관계

2026-12-03 · `SECONDARY_AI` · 외부 문헌은 2026-12-01~03에 조회했다. 여기 적은 관계는 AI의 비교이며
사용자 정의를 바꾸지 않는다. CHU를 아래 어느 것과도 동일시하지 않는다. 주장 ID는 [CLAIMS](CLAIMS.md)를 따른다.

| 선행 개념 | 그쪽의 주장 | CHU와 겹치는 점 | 다른 점·미정 |
|---|---|---|---|
| Tegmark의 Computable Universe Hypothesis | 물리적 실재인 수학적 구조가 계산가능 함수로 정의된다. 수학적 우주 가설에 Gödel 관련 반론을 피하려고 붙인 제한이다 ([개요](https://en.wikipedia.org/wiki/Mathematical_universe_hypothesis)) | 이름과 "우주도 계산가능한 것" 이라는 방향 (C14·C15) | CUH는 물리적 실재가 수학적 구조 **그 자체**라는 존재론이다. CHU는 컴퓨터·뇌·우주를 한 관점으로 다루는 포괄 개념이고 그 동일성 주장을 하지 않는다. CUH가 받은 "내용이 없다"는 비판([Aaronson](https://www.scottaaronson.com/blog/?p=1753))은 C15에도 그대로 적용될 수 있다 |
| 범계산주의와 사소성 논증 | Putnam·Searle: 구현 기준이 느슨하면 모든 물리계가 모든 계산을 구현하므로 계산적 기술은 공허하다. 대응은 구현에 반사실·기제 제약을 두는 것이고 합의된 해법은 없다 ([2024 현황](https://link.springer.com/article/10.1007/s10670-024-00851-2)) | C15·C17은 범계산주의의 한 형태로 읽힌다 | CHU는 아직 "무엇이 계산을 구현하는가"의 기준을 정하지 않았다(C15의 미명세 부분, Q03·Q06). 기준이 없으면 사소성 논증을 피하지 못한다. 배제 조건 제안은 [CLAIMS](CLAIMS.md#배제와-반증-조건-ai-제안) |
| Pratt의 Chu space | 집합 Σ 위의 행렬 `r : A × X → Σ`. Barr의 Chu 구성에서 나온 *-자율 범주이고 선형논리의 모형이다 ([Pratt 1999](https://ncatlab.org/nlab/files/Pratt-ChuSpaces.pdf), [nLab](https://ncatlab.org/nlab/show/Chu+construction)) | 철자. 과거 연구가 의미론적 다리를 탐색했다 ([기록](../CHU_Pratt_Semantic_Bridge.md)) | 이름의 유래가 다르다(Po-Hsiang Chu라는 사람 이름과 Computable Hyper Universe의 약자). 과거 다리 문서는 탐색 기록이고 대응 함자나 정리는 없다 |
| Wolfram의 하이퍼그래프 모형과 Ruliad | 상태가 하이퍼그래프이고 변화가 재작성이다. Ruliad는 가능한 모든 계산의 얽힌 극한이고, 계산적으로 유한한 관찰자가 그 일부를 표본한다 ([MathWorld](https://mathworld.wolfram.com/Ruliad.html), [Rickles 외 2023](https://arxiv.org/abs/2308.16068)) | 명제 Ⅰ의 근거 중 하나이고 `lean/CHU_WolframRewrite.lean`이 재작성·multiway를 빌려 쓴다 | 물리 이론으로서는 기존 물리와 구별되는 정량 예측이 없다는 비판이 주류다 ([Scientific American](https://www.scientificamerican.com/article/physicists-criticize-stephen-wolframs-theory-of-everything)). CHU는 이 모형이 실제 우주의 이론이라는 주장에 의존하지 않는다. Ruliad와의 동일성·비동일성은 증명한 적이 없다 ([FORMAL_BOUNDARY](FORMAL_BOUNDARY.md)) |

## 명제별로 문헌이 요구하는 조건

- **명제 Ⅰ (C04·C18).** 기술 길이의 "최소"는 기준 언어 쌍에 따른 상수만큼만 정해진다 ([불변성 정리](https://en.wikipedia.org/wiki/Kolmogorov_complexity)).
  역할을 표시한 incidence 그래프도 n항 관계를 무손실로 담으므로, 보편적 최소 비용은 과제·비용 모형·허용 오차를 고정해야
  판정할 수 있는 주장이 된다. 고정한 기준은 [CLAIMS](CLAIMS.md#명제-Ⅰ-판정-기준-측정-전-고정)에 있다.
- **명제 Ⅱ (C19).** 생성 모델이 기존 진단을 통과해도 내재 월드모델은 훨씬 덜 일관적일 수 있다
  ([Vafa 외 2024](https://arxiv.org/abs/2406.03689)). "시뮬레이터"는 충실도 측정 없이 사실로 쓰지 않는다.
- **명제 Ⅲ (C20).** 외부 읽기·쓰기 메모리를 붙인 LLM은 범용 튜링 기계를 흉내 낼 수 있고
  ([Schuurmans 2023](https://ar5iv.arxiv.org/html/2301.04589)), log 정밀도 트랜스포머 단독은 TC0 안에 있다
  ([Merrill·Sabharwal](https://par.nsf.gov/servlets/purl/10437680)). 그래서 튜링 완전성은 "LLM + 무제한 외부 메모리 + 무제한 단계"라는
  조건을 붙인 agent에 대한 주장으로만 성립한다. C20의 해소 조건과 같다.
- **우주의 계산가능성 (C14·C15).** 계산가능한 초기 조건에서 계산 불가능한 해가 나오는 파동방정식 사례가 있다
  ([Pour-El·Richards 1981](https://en.wikipedia.org/wiki/Computability_in_Analysis_and_Physics)). 결과는 노름 선택에 의존하고
  물리적으로 실현 가능하다는 뜻은 아니지만, "물리 법칙으로 기술되면 계산가능하다"를 전제로 쓸 수 없다는 근거다.
