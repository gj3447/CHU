# CHU · HSWM · USL — 하나의 하이퍼그래프 생태계

2026-10-13 범위 반영 · [CHU / CHU_OS 원문과 해석](canon/CHU_AND_CHU_OS.md). 모든 것을 하이퍼그래프로 보는 사용자 관점에서 계산가능한 것은 모두 CHU이며 인지는 필수조건이 아니다. CHU_OS는 그 범위 안의 특정 컴퓨터 기반 운영체제 구현이다. 우주도 월드모델 CHU라는 관점은 사용자에게 귀속한다. 아래 기존 관계 지도는 이 구분으로 읽는다. 실행·통합 완료 여부는 [current engineering view](engineering/README.md)와 [`os/README.md`](https://github.com/gj3447/CHU_OS/blob/main/os/README.md)의 증거 범위로 확인한다.

| 저장소 | 한 줄 정체성 | 권위 |
|---|---|---|
| [**CHU**](https://github.com/gj3447/CHU) | 계산가능한 모든 것을 포괄하는 개념; 인지는 필수조건이 아님 | SECONDARY_AI 해석 ([최신 원문](canon/sources/USER_PRIMARY_CHU_COMPUTABLE_SCOPE_2026-10-12.txt), [과거 범위](canon/sources/USER_PRIMARY_CHU_HSWM_SCOPE_2026-09-27.txt)) |
| [**CHU_OS**](https://github.com/gj3447/CHU_OS) | 별도 저장소의 컴퓨터 기반 운영체제 구현. CHU에는 이론 검사용 Rust 프로토타입과 분리 시점의 참조 명세가 있다. | SECONDARY_AI 해석 ([명명 원문](canon/sources/USER_PRIMARY_CHU_CHU_OS_2026-10-12.txt), [이관 상태](docs/CHU_CHU_OS_REPOSITORY_SPLIT.md)) |
| [**HSWM**](https://github.com/gj3447/HSWM) | CHU 안의 **LLM 전용** 하이퍼그래프 AI — Semantic Weight 그래프가 상태, LLM이 국소 연산자 | USER_PRIMARY ([범위](canon/sources/USER_PRIMARY_CHU_HSWM_SCOPE_2026-09-27.txt)) |
| [**USL**](https://github.com/gj3447/USL) | Universal Semantic Link — 서로 다른 시스템의 자원을 **의미 + 이름 있는 역할 + 실제 참조**로 묶는 n항 연결 문법·바인딩 도구 (자체 DB 없음) | USL README |

```mermaid
flowchart TB
  CHU["CHU — 계산가능한 모든 것을 포괄"]
  CHU_OS["CHU_OS — 컴퓨터 기반 운영체제 구현"]
  CHU_OS -->|"구현 대상 (동일성 아님)"| CHU
  HSWM["HSWM — LLM 하이퍼그래프 AI"]
  WM["비-LLM 월드모델·시뮬레이터"]
  USL["USL — n항 의미 연결 문법·바인딩"]
  CHU -->|"개념적 포함 (USER_PRIMARY)"| HSWM
  CHU -->|"개념적 포함 (USER_PRIMARY)"| WM
  USL -->|"하이퍼엣지 표기·저장소 간 바인딩"| CHU
  USL -->|"작업환경 연결 준비 조건"| HSWM
  HSWM -->|"형식화한 계산 성질의 Lean 근거"| CHU
```

## 서로에게 무엇인가 (`SECONDARY_AI` 대응 — 각 저장소 자체 정의는 바꾸지 않음)

| 관계 | 내용 |
|---|---|
| **CHU ⊇ HSWM** | 사용자 정의 그대로. HSWM은 CHU OS 위에서 살도록 정의된 LLM AI이며, 계획상 CHU OS의 메모리·파일시스템이 HSWM의 Semantic Weight 그래프를 담는 기반이 된다. 현재 guest HSWM 통합은 완료되지 않았다. ([3대원칙](canon/AI_NATIVE_THREE_PRINCIPLES.md) ③: LLM = ROM, CHU = 메모리, Semantic Weight = 프로그램) |
| **USL ↔ CHU** | USL 링크 = `meaning + participants[{role, resource}]` = **역할 있는 n항 하이퍼엣지**. "checkout이 이동해도 자원 ID는 유지하고 표현(경로·URL·commit)만 고른다"는 USL 원칙은 CHU의 "정체성은 ID, 경로는 뷰" 원칙과 같다. 그래서 CHU OS는 저장소 **밖** 자원과 저장소 **사이** 연결을 USL 문법으로 표기한다. USL은 DB가 아니므로 상태의 정본은 CHU store가 갖고, USL은 그것을 가리키고 묶는다. |
| **USL ↔ HSWM** | HSWM 연결 실행 전에는 USL 작업환경 등록·소유자 승인·도달성 확인이 필요하다(공통 AGENTS 블록). USL `connections/hswm/`이 HSWM 연구 자료를 바인딩한다. |
| **HSWM → CHU** | 3대원칙의 계산적 핵심은 HSWM `formal/`에서 Lean 검증됐고 CHU는 그것을 링크로 인용한다 ([증명 상태](canon/AI_NATIVE_THREE_PRINCIPLES.md#증명-상태-2026-09-29-재검증)). |

## 비행기맨을 업무 영역의 CHU에 적용할 때

비행기맨의 사용자 원문은 **성부**를 에이전트 아키텍처, **성자**를 HSWM 프로그래밍, **성령**을 MCP·CLI 도구로 둔다. 도메인 지식은 성자에서 시작한다. CHU 자체의 범위는 계산가능 하이퍼우주이며, 이 저장소는 그 개념의 원문과 형식화를 소유한다. 아래 설명은 비행기맨으로 업무를 수행하는 도메인 CHU에 대한 공학적 대응이다. [위격별 사용자 원문](https://github.com/gj3447/bhgman/blob/28d282be9467a98c868452a7350ba7b2a45cb43c/provenance/20261203-trinity-user.txt) · [도메인 지식에 관한 사용자 원문](https://github.com/gj3447/bhgman/blob/28d282be9467a98c868452a7350ba7b2a45cb43c/provenance/20261206-trinity-domain-user.txt) · [CHU의 범위](canon/CHU_AND_CHU_OS.md)

2026-12-09 사용자는 진행 중인 스페이스걸 관련 연구에서 비행기맨을 기반으로 **성령과 성자를 개발한다**고 명시했다. 이 발화는 해당 연구의 개발 대상을 정한다. [개발 범위를 밝힌 사용자 원문](https://github.com/gj3447/bhgman/blob/7630ca1a527dc5ac255c9d7f53f5923d454d4ae5/provenance/20261209-son-spirit-development-user.txt)

도메인 CHU에는 **무엇을 어떤 근거로 판단할지**와 **그 근거를 어느 도구로 얻을지**를 연결한다. 성자는 입력의 적용 범위와 진행·보류 기준을 선언한다. 성령의 모니터는 대상 판본과 관측값을 돌려주고, 콘트롤러는 권한이 있는 변경을 수행한다. 성부는 프로그램과 작업을 연결하고 권한·중단·재개를 관리한다. 각 도구의 구현과 공통 실행기는 그 소유 저장소에서 연결해 쓸 수 있다. [위격별 책임과 실행 예](https://github.com/gj3447/bhgman/blob/28d282be9467a98c868452a7350ba7b2a45cb43c/docs/RESEARCH_ATLAS.md#trinity)

예를 들어 비행기맨의 `check-report` 사례에서는 `unit`과 `integration` 보고서가 모두 2건 통과·0건 실패여도 성자는 각각 `ACCEPT`와 `HOLD`를 내린다. 지정된 시험 이름까지 맞아야 한다는 기준이 결과를 가른다. CHU 통합본의 공리 11·12 검사는 Lean 모델의 관찰을 검증하고, 이 실행 사례는 같은 수치를 어느 업무에 적용할지 검증한다. [판정 프로그램](https://github.com/gj3447/bhgman/blob/28d282be9467a98c868452a7350ba7b2a45cb43c/programs/check-report.json) · [통합본의 반례 검사](tests/test_lean_axioms.py)

## 실제 연결 지점

- **USL 바인딩**: [`gj3447/USL/connections/chu/`](https://github.com/gj3447/USL/tree/master/connections/chu) — CHU·HSWM·USL 자원을
  고정 commit·SHA-256으로 결속하고, 위 관계를 USL 링크(하이퍼엣지)로 기록. 사용법: [USL `docs/CHU_CONNECTION.md`](https://github.com/gj3447/USL/blob/master/docs/CHU_CONNECTION.md).
- **작업환경 연결 규칙**: CHU의 [소유 규칙](docs/agent-rules/OWNER.md)에 USL 작업환경의 범위·승인·도달성 조건이 있다.
- **공통 라이선스**: 세 저장소 모두 AGPL-3.0-or-later 또는 별도 상용 라이선스, © Ra Gyeongjun ([LICENSING.md](LICENSING.md)).
- **로컬 배치**: `~/CD/{CHU,HSWM,USL}`은 개발자의 한 작업공간 투영이다. 자원 정체성이나 통합 완료 증거가 아니며, 상대 링크는 그 배치에서만 해석된다.
- **CHU OS 계획과의 연결**: [계획](https://github.com/gj3447/CHU_OS/blob/main/plan/CHU_OS_PLAN.md)의 T31(링크 추출)·T42(에이전트 포트)·T52(분산 백엔드)는 USL 바인딩과 HSWM 실행 경로를 재사용한다.
