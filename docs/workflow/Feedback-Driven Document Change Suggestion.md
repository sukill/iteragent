# Feedback-Driven Document Change Suggestion

**기반 문서**: 멀티 컨텍스트 전략 기반 에이전틱 워크플로우
**목표**: 유저 피드백을 반영해 문서에 대한 **변경점을 제안(suggestion)**한다.
(문서를 직접 정제·수정하는 것이 아님. 전 과정은 멀티 에이전트 오케스트레이션으로 설계된다.)

Step 3의 병렬 검증이 의미 있으려면, Step 1(설계)과 Step 2(자원 확보)도 다중 관점을 수용하는 구조여야 한다.
즉, Step 1에서 어떤 에이전트를 포크할지, Step 2에서 각 에이전트에게 어떤 맞춤형 자원(컨텍스트)을 줄지를 명시적으로 결정한다.

## 1. 4단계와 컨텍스트 유형 매핑

| 단계 | 워크플로우 액션 | 문서 변경 제안 도메인에서의 주력 컨텍스트 | 기술적 운용 |
| :--- | :--- | :--- | :--- |
| **Phase 1** | **Scaffolding** | **Guideline, Meta** | 분화: 공통 지침 → 에이전트별 Sub-Guideline |
| **Phase 2** | **Resource Loading** | **Knowledge, Few-shot** | 격리: 역할별 지식·스타일만 선택 로드 |
| **Phase 3** | **Execution & Verification** | **Recent Conversation** | 상호작용: 타 에이전트 제안 초안을 대화 이력으로 수용·비판 |
| **Phase 4** | **Synthesis & Disclosure** | **Total Context, Meta** | 통합·공개: 최종 제안 정리 + 검증 근거 고지 |

## 2. Phase 1. Feedback-Driven Multi-Context Scaffolding

**컨텍스트 핵심**: 가이드라인 세분화 및 페르소나 화

### 2-1. 의도 분석 및 Meta-Context 생성

* 피드백의 성격을 파악한다: 교정 / 확장 / 스타일 변경 / 팩트 수정 등.
* 이 분석 결과를 Meta-Context로 고정한다.
    * (예: "기술적 오류 수정", "사용자 톤 유지 필수", "가이드라인 엄격 준수")

### 2-2. 에이전트 포크 설계 (Agent Forking Strategy)

* 상호 검증을 위해 필요한 에이전트 군을 구성한다.
* 예:
    * **메인 에이전트**: 사용자 페르소나·말투 반영, 변경 제안 초안 작성.
    * **비판적 검증자**: 가이드라인 한계·지침 위반 관점에서 검토.
    * **팩트 체크 전문가**: 사실 관계·최신 정보 관점에서 검토.

### 2-3. 에이전트별 요구사항 정의 (Sub-Guideline & Guardrails)

* 공통 Guideline을 각 에이전트 목적에 맞게 Sub-Guideline으로 파생시킨다.
* **비판적 검증자**: "지침 위반 사례를 찾아라", "생략된 리스크를 지적하라" 등 Guardrails 중심.
* **메인 에이전트**: 사용자 말투·문서 톤을 복제한 Few-shot 중심 가이드 부여.
* 각 에이전트에 **평가 지표(Scorecard)**를 설정해 검증 기준을 명시한다.

## 3. Phase 2. Distributed Resource Loading

**컨텍스트 핵심**: 지식의 비대칭적 배분

### 3-1. 역할 기반 자원 배분 (Role-based Loading)

* **공유(Shared)**: 모든 에이전트가 공유하는 Meta-Context, 공통 Guideline, 문서 목적·제약.
* **격리(Isolated)**:
    * **팩트 체크 전문가**: 최신 뉴스·기술 문서·도메인 Knowledge(RAG) 위주.
    * **스타일/메인 에이전트**: 기존 문서 톤앤매너가 담긴 Recent Conversation + 스타일 Few-shot.
    * **비판적 검증자**: 가이드라인 원문·검증 체크리스트(Guardrails) 위주.

### 3-2. 공유 컨텍스트와 개별 컨텍스트 분리

* 모든 에이전트가 알아야 할 공통 정책과, 특정 에이전트만 깊게 볼 심층 데이터를 분리한다.
* 이를 통해 데이터 과부하·Attention 간섭을 줄이고, 역할별 집중력을 확보한다.

## 4. Phase 3. Parallel Execution & Cross-Verification

**컨텍스트 핵심**: 대화 이력의 동적 확장

### 4-1. 병렬 제안 초안 (Parallel Drafting)

* 각 에이전트가 할당된 컨텍스트만으로 **문서에 대한 변경 제안(초안)**을 독립적으로 도출한다.

### 4-2. 교차 비판 및 성찰 (Cross-Examination)

* 에이전트 A의 제안 초안이 에이전트 B에게 새로운 Recent Conversation으로 주입된다.
* B는 자신의 Guideline(검증 지침)·Guardrails로 A의 결과물을 평가한다.
* 이 과정에서 **"가이드라인을 맹목적으로 따르느라 생략된 리스크"**가 수면 위로 드러난다.

### 4-3. 충돌 조정 및 합의 (Consensus Building)

* 여러 에이전트의 대화가 쌓여 복합 Recent Conversation이 형성된다.
* 조정자 역할(또는 합의 규칙)이 기술적 근거를 바탕으로 최종 논리를 보정한다.
    * (중재 시 Guideline vs Knowledge 우선순위 정책을 두면 좋다.)

## 5. Phase 4. Final Synthesis & Transparency

**컨텍스트 핵심**: 최종 컨텍스트 정제 및 메타 데이터 공개

### 5-1. 통합 변경 제안(Suggestion) 정리

* Phase 1~3에서 파편화된 논리를 일관된 Guideline + Recent Conversation 흐름으로 통합한다.
* 합의된 내용을 사용자 톤앤매너에 맞는 **최종 문서 변경 제안(suggestions)**으로 정리한다.
    * (문서를 직접 수정하지 않고, 변경점을 제안으로만 제시한다.)

### 5-2. 검증 과정 고지 (Verification Disclosure)

* 에이전트 간 갈등·수정 근거를 Meta-Context 형태로 사용자에게 공개한다.
* 상호 검증 과정에서 발생한 주요 쟁점과, 가이드라인 보완을 위해 취한 조치를 투명하게 밝힌다.

### 5-3. 후속 시나리오 제안

* 현재 컨텍스트를 바탕으로 다음에 발생할 수 있는 Recent Conversation 방향을 예측한다.
* 검증 과정에서 도출된 잠재적 리스크·대안을 제안으로 전달한다.

## 6. 문서 변경 제안 도메인: 컨텍스트 운용 요약

| Phase | 주력 컨텍스트 | 문서 변경 제안에서의 구체적 운용 |
| :--- | :--- | :--- |
| **1. Scaffolding** | **Guideline, Meta, Guardrails, Few-shot** | 의도 분석 → Meta 생성; 공통 Guideline → 메인/검증자/팩트별 Sub-Guideline·Guardrails·Few-shot 분화 |
| **2. Loading** | **Knowledge, Few-shot, Recent Conversation** | 팩트 전문가↔Knowledge, 메인↔스타일 Few-shot·기존 대화, 검증자↔가이드라인·체크리스트 |
| **3. Verification** | **Recent Conversation** | 각 에이전트 제안 초안 → 타 에이전트의 Recent Conversation으로 주입 → 교차 비판 → 합의 |
| **4. Synthesis** | **Total Context, Meta** | 통합 제안 정리 + 검증 근거·쟁점 Meta로 공개 + 후속 시나리오 제안 |

## 7. 요약: 무엇이 달라졌나?

* **목표**: 유저 피드백 반영 문서 변경 제안(suggestion). 직접 정제·수정이 아님.
* **Phase 1**은 '무엇을 할까'가 아니라 **'누구를 투입할까'**와 어떤 Sub-Guideline·Guardrails·Few-shot을 줄지를 결정한다.
* **Phase 2**는 모든 데이터를 한곳에 넣지 않고 **역할별 컨텍스트 격리(Knowledge / Few-shot / Guardrails)**로 자원을 나눈다.
* **Phase 3**는 자아성찰이 아니라 **에이전트 간 교차 비판(Recent Conversation 확장)**으로, 각 에이전트가 변경 제안 초안을 내고 상호 검증한다.
* **Phase 4**는 합의된 내용을 **최종 변경 제안(suggestions)**으로 정리하고, **검증 근거(Meta)**를 함께 공개한다.

이렇게 설계하면 **"가이드라인을 맹목적으로 따르지 않고 한계를 보완하는 것"**이 에이전트 간 논의를 통해 반영되고, 그 결과는 문서에 대한 변경점 제안으로만 전달된다.
