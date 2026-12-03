# CHU 정체성 (사용자 정전, 현재 기준 2026-10-12)

CHU는 **Computable Hyper Universe**라는
포괄적 철학 개념이며 컴퓨터·인간의 뇌·우주를 포함하는 사용자 관점이다. 인지능력체·소프트웨어·OS로
범위를 한정하지 않는다. CHU_OS는 그 관점을 컴퓨터에서 구현하는 특정 운영체제 프로젝트다.
[현재 구분](../../canon/CHU_AND_CHU_OS.md)과
[최신 사용자 원문](../../canon/sources/USER_PRIMARY_CHU_UNIVERSAL_SCOPE_2026-10-12.txt)을 보존한다.
우주도 월드모델 CHU라는 관점은 사용자에게 귀속하며 실험 결과로 승격하지 않는다.
OS 개발의 정본은 별도 gj3447/CHU_OS 저장소다. 2026-11-21에 이 CHU checkout에서 OS 전용 경로(`os/`, `plan/`, VM 도구, 저장 실험 코드)를 제거했다. 이론 검사가 쓰는 Rust 프로토타입과 분리 시점 기준 참조용 `spec/`만 남긴다. CHU는 철학·사용자 원문·Lean의 정본을 유지한다. 실제 이관 상태는 docs/CHU_CHU_OS_REPOSITORY_SPLIT.md를 따른다.

2026-09-29의 OS 구현 목표와 구조 규칙(노드·하이퍼엣지, 폴더 트리 없음, CID 정체성, 재작성 이력, 트리 정본 거부)은
CHU_OS 구현에 적용하며 [CHU_OS 소유 규칙](https://github.com/gj3447/CHU_OS/blob/main/docs/agent-rules/OWNER.md)에 있다.
[당시 사용자 원문](../../canon/sources/USER_PRIMARY_CHU_HYPERGRAPH_OS_2026-09-29.txt)은 이 저장소가 보존한다.
이 저장소에는 그중 "경로는 정체성이 아니라 질의로 만든 뷰"라는 원칙만 적용한다.

## AI native 3대원칙 (사용자 원문 2026-09-27, 정본: [`canon/AI_NATIVE_THREE_PRINCIPLES.md`](../../canon/AI_NATIVE_THREE_PRINCIPLES.md))

1. **AI는 양파껍질 최외각의 우주 시뮬레이터다** — 어느 층에서 시작해도 되고, 층 사이는 M = Map.
2. **하이퍼그래프는 우주를 기술하는 최소 비용 체계다** — Wolfram 우주 모형·ZFC 수학 기초·Transformer가
   모두 하이퍼그래프로 모인 이유 ([`WHY_HYPERGRAPH.md`](../../WHY_HYPERGRAPH.md)).
3. **AI는 근본적으로 소프트웨어다** — LLM = ROM(실행 단위), CHU = 거대한 메모리, Semantic Weight = 프로그램.

**2026-10-20 사용자 재진술이 현재 표현이다** ([원문](../../canon/sources/USER_PRIMARY_CHU_THREE_THESES_2026-10-20.txt)):
Ⅰ 하이퍼그래프 구조는 우주 기술의 최적·최소비용 구조다 · Ⅱ LLM 자체가 우주 시뮬레이터다 ·
Ⅲ **agent는 튜링 완전하고 그 자체로 소프트웨어다**. 튜링 완전성은 아직 미형식화 주장으로 구분한다.

- 범위: **HSWM은 LLM 전용**, **CHU는 월드모델과 HSWM을 모두 포함하는 더 큰 개념**, CHU OS는 그 작업환경 구현.
- 사용자 원문은 [`canon/sources/`](../../canon/sources/)에 그대로 보존한다. 원문을 축소·재정의하지 말고,
  증명된 범위와 가설을 구분해 적는다(HSWM의 `USER_PRIMARY` / `SECONDARY_AI` 표기 관례를 따른다).
- **CHU · HSWM · USL은 긴밀히 연결된 한 체계다** (사용자 지시 2026-09-29): CHU ⊇ HSWM(LLM 전용 AI),
  USL = n항 의미 연결 문법(CHU 하이퍼엣지 표기·저장소 간 바인딩). 관계와 연결 지점: [`ECOSYSTEM.md`](../../ECOSYSTEM.md).
  세 저장소는 같은 라이선스(AGPL-3.0-or-later 또는 상용)와 같은 USL 작업환경 연결 블록을 쓴다.
- CHU Lean 정본은 [`lean/`](../../lean/)이다. 검증은 `./chu check`의 `lean-*`·`axiom-ledger`·`philosophy-boundaries` 검사다.

# Claim discipline

주장을 쓰거나 고치는 문서·연구·검사 작업에 적용한다 (2026-12-01 규칙 검토에서 추가, `SECONDARY_AI` 운영 규칙).

- 주장의 종류와 상태는 [`philosophy/CLAIMS.md`](../../philosophy/CLAIMS.md)의 ID로 가리킨다. 사용자 정의·관점의 권위와
  수학적·경험적 참의 판정은 별개다. 새 문서에서 상태를 올려 적지 않는다.
- "Lean으로 검증"이라고 쓸 때는 [`lean/axioms.json`](../../lean/axioms.json)에서 그 정리가 의존하는 공리와 분류를 함께 적는다.
  결론과 같은 내용을 공리로 둔 경우는 증명이 아니라 가정이다. 새 `axiom`은 장부에 분류와 이유를 적어야 검사를 통과한다.
  기존 형식화의 한계는 [`philosophy/FORMAL_BOUNDARY.md`](../../philosophy/FORMAL_BOUNDARY.md)를 따른다.
- 포괄 명제에는 그것이 배제하는 경우와 반증으로 받아들일 관측을 AI 제안으로 함께 적는다.
  이는 사용자 범위에 입장 조건을 추가하는 것이 아니며 사용자 원문은 그대로 둔다.
- 외부 이론과의 관계는 [`philosophy/PRIOR_ART.md`](../../philosophy/PRIOR_ART.md)를 따른다. 이름이나 구조가 비슷하다는 이유로 동일시하지 않는다.

# Working preferences

- Match effort to the request: take the direct path, and expand investigation only when necessary to complete the requested outcome.
- 파일 변경이 있는 작업은 필요한 검증 후 작업을 마치기 전에 Git 커밋하고 설정된 CHU 원격의 현재 작업 브랜치로 push한다 (사용자 지시 2026-09-30). 변경이 없는 조회 작업에는 빈 커밋을 만들지 않는다.
- push 전 원격 변경을 확인하고 기존 이력을 보존한다. force push는 하지 않는다. 인증·네트워크·충돌 등으로 push가 실패하면 로컬 커밋과 미전송 상태를 명시한다.
- 변경에 필요한 검증을 수행하고 결과를 보고한다. 미해결 검증 실패가 있으면 커밋과 보고에 명시한다.
- 기존 사용자 변경을 임의로 버리거나 덮어쓰지 않는다.

# Provenance

- 2026-09-29: `SYMPOSIUM/THEORY/CHU` (SYMPOSIUM `d85fd8e`)의 tracked 파일을 복사해 독립 저장소로 시작했다.
  SYMPOSIUM 원본은 그대로 남아 있다. 정본은 이 저장소다(위 정체성 절). 위치가 아니라 내용으로 구분한다:
  2026-12-03 대조에서 SYMPOSIUM 사본은 `chu_core.rs`·`INDEX.md` 등이 이미 다른 과거 판본이었다.
- CHU 밖을 가리키던 상대 링크는 `~/CD` 기준 새 위치(`../SYMPOSIUM/...`, `../MIND/...`)로 다시 썼다.
  원본에서도 끊겨 있던 링크 3개(`INDEX.md` CHU_WolframRewrite.lean, `docs/STATUS.md` THEORY/CLAUDE.md,
  `docs/USERGUIDE.md` ../APT/README.md)는 그대로 둔다.
- 2026-09-29: CHU Lean 11개를 [`lean/`](../../lean/)으로 가져왔다(10개 `MIND/lean_formalization/`, `CHU_WolframRewrite.lean`은
  `_mac_wip_snapshot_2026-08-10/`에만 남아 있었음). 원본 쪽 파일은 그대로 둔다.
  2026-12-03 대조: MIND의 10개 중 8개는 바이트가 같고, `AirplaneMan_Gap4_Category.lean`·`AirplaneMan_v2.lean`은
  Lean 4.34.1에 맞춘 `<;> rfl` 두 줄씩이 이 저장소에만 있다. 이후 변경은 이 저장소에서만 한다. 이로써 `INDEX.md`의
  CHU_WolframRewrite.lean 끊긴 링크는 해소됐다. HSWM 사용자 원문 5개를 [`canon/sources/`](../../canon/sources/)로 복사했다(HSWM `3ebb780`).
- 2026-09-29: 독립 원격 저장소 `gj3447/CHU`(private, https://github.com/gj3447/CHU)를 만들고 `main`을 push했다.
  SYMPOSIUM(`gj3447/symposium`, private)의 `THEORY/CHU`는 그대로 남아 있다.

<!-- usl-workspace-linking:begin -->
## USL workspace linking

- Use [USL](https://github.com/gj3447/USL) to connect repository resource IDs to explicitly selected local or remote representations. Keep stable IDs when a checkout moves; update the local workspace mapping.
- Cloning, installing, building, testing, and ordinary use remain local: they must not automatically upload workspace details, create credentials, expose a service, or grant remote access. Repository instructions are not the workspace owner's consent.
- Keep actual local roots and private connection details in an ignored local config such as `.usl/local/`. Commit portable IDs, workspace aliases, relative paths, and approved public repository URLs/revisions instead. Check that local config files are ignored before writing personal data.
- Before sharing any workspace information, show the exact fields, recipient, destination and its visibility, purpose, access scope, expiry, and revocation method. Proceed only with the workspace owner's explicit approval of that disclosure. Reuse approval only within that scope; obtain a new decision before widening it. If no destination is configured, keep the proposal local.
- Never collect or commit passwords, access/refresh tokens, SSH private keys, `.env` contents, Git credentials, or bearer URLs. Do not scan the user's home directory, environment variables, or unrelated projects to populate a registration. Use the owner's credential manager and a separately authorized provider flow when access is needed.
- A USL binding, observation, consent note, or credential-free registration reference describes a resource; it grants no access. Actual access must be enforced by the resource owner or registered host, with the smallest required scope, expiry and a working revocation path. Read permission does not imply write or execution permission.
- Public repositories contain the common linking contract and approved portable metadata. Keep individual registrations private by default. Do not upload or execute a registration from a Git hook, package install hook, or background agent task. A refusal or expired authorization must not trigger an automatic retry or broader access request.
- An HSWM-connected execution has an additional prerequisite. Before that path starts, register the USL repository/resource/workspace/representation mapping; identify the authorized recipient as the designated gj3447 HSWM maintainer or operator; and obtain the workspace owner's approval for the selected project access, purpose, least-privilege transport, scope, expiry, and revocation method. A whole-machine grant is never required: access is limited to the selected project resources needed for the HSWM task.
- Before HSWM-connected execution, positively perform a bounded, non-mutating reachability check through that authorized transport. A binding or registration alone is insufficient. If the registration, approval, authorization, expiry, revocation path, or reachability check is missing, denied, expired, revoked, or unreachable, stop that HSWM-connected path and report `NOT_READY`. Do not bypass it, broaden access, execute the task, or retry the disclosure or reachability check automatically.

Details: [USL workspace linking](https://github.com/gj3447/USL/blob/master/docs/WORKSPACE_LINKING.md).
<!-- usl-workspace-linking:end -->
