# 프로젝트 아키텍처 가이드 (Project Architecture Guide)

이 문서는 본 프로젝트가 채택한 **DDD(Domain-Driven Design) + 헥사고날 아키텍처(Hexagonal Architecture)** 구조를 설명합니다.  
향후 개발 및 AI/LLM과의 협업 시 이 구조를 준수하여 코드를 작성해야 합니다.

---

## 1. 아키텍처 핵심 원칙

1.  **도메인 중심(Domain-Centric)**: 비즈니스 로직은 프레임워크나 인프라에 의존하지 않고 독립적으로 존재해야 합니다.
2.  **모듈러 모놀리스(Modular Monolith)**: 마이크로서비스처럼 물리적으로 분리하지 않더라도, 논리적으로 강하게 격리된 도메인 모듈 구조를 유지합니다.
3.  **포트 앤 어댑터(Ports and Adapters)**: 외부와의 통신은 항상 인터페이스(Port)를 통해 이루어지며, 구현체(Adapter)는 도메인 영역 바깥에 위치합니다.

---

## 2. 디렉토리 구조 (Directory Structure)

`app/domain` 폴더를 최상위 루트로 하여, 각 **주 도메인(Bounded Context)** 별로 폴더가 생성됩니다.

### 기본 구조

```bash
app/domain/
└── {MainDomain}/               # 예: agent (주 도메인, Bounded Context)
    ├── domain/                 # [Core Domain Layer] 순수 비즈니스 로직
    │   ├── {SubDomain}/        # 예: execution, synthesis (서브 도메인)
    │   │   ├── service/        # 도메인 서비스 (여러 엔티티 간 로직)
    │   │   ├── model/          # 엔티티, VO (Value Object)
    │   │   └── port/           # 인터페이스 정의 (Outbound Port: Repository, External API)
    │
    ├── application/            # [Application Layer] 유즈케이스 및 오케스트레이션
    │   ├── *use_case.py        # 유즈케이스 인터페이스 및 구현체 (Inbound Port)
    │   ├── *dto.py             # 데이터 전송 객체 (Command, Result)
    │   └── service/            # (Optional) 복잡한 오케스트레이션 로직
    │
    ├── infrastructure/         # [Infrastructure Layer] 기술적 구현체 (Adapters)
    │   ├── repository/         # DB 접근 구현체
    │   └── adapter/            # 외부 시스템 연동 구현체
    │
    └── interface/              # [Presentation/Interface Layer]
        └── api/                # Controller, Router
```

### 계층별 상세 설명

#### 1. 주 도메인 (Main Domain / Bounded Context)
*   **위치**: `app/domain/{MainDomain}`
*   **설명**: 특정 비즈니스 문제 영역을 해결하는 독립적인 단위입니다. (예: `agent`, `user`, `payment`)
*   **원칙**: 다른 도메인의 내부 구현을 직접 참조하지 않으며, 공개된 API나 이벤트를 통해서만 소통합니다.

#### 2. 서브 도메인 / 도메인 레이어 (Domain Layer)
*   **위치**: `app/domain/{MainDomain}/domain/{SubDomain}`
*   **설명**: 가장 핵심적인 비즈니스 규칙과 상태가 존재하는 곳입니다.
*   **구성요소**:
    *   **Entity & VO**: 데이터와 행위를 가진 핵심 객체.
    *   **Domain Service**: 특정 엔티티에 속하지 않는 도메인 로직.
    *   **Port (Interface)**: 외부 의존성을 역전시키기 위한 인터페이스 정의 (`Repository` 인터페이스 등).
*   **의존성**: **외부의 어떤 코드도 import 하지 않습니다.** (Python 표준 라이브러리 및 순수 유틸리티 제외)

#### 3. 애플리케이션 레이어 (Application Layer)
*   **위치**: `app/domain/{MainDomain}/application`
*   **설명**: 도메인 객체들을 조율하여 사용자의 요청(Use Case)을 처리합니다.
*   **구성요소**:
    *   **Use Case**: 입력(Command)을 받아 도메인 로직을 실행하고 출력(Result)을 반환.
    *   **Orchestration**: 여러 도메인 서비스나 외부 포트를 호출하여 흐름을 제어.
*   **의존성**: `domain` 레이어만 의존합니다.

#### 4. 인프라스트럭처 레이어 (Infrastructure Layer)
*   **위치**: `app/domain/{MainDomain}/infrastructure` (필요 시 생성)
*   **설명**: 실제 기술적인 구현체가 위치합니다. DB, 외부 API, 메시지 큐 등.
*   **구성요소**: Repository 구현체, External API Client.
*   **의존성**: `domain` (Port 구현), `application` 등을 참조할 수 있습니다.

---

## 3. 개발 가이드라인 (LLM 참조용)

1.  **유즈케이스 생성 시**:
    *   `app/domain/{MainDomain}/application` 폴더에 `*_use_case.py` 형태로 생성합니다.
    *   인터페이스와 구현체를 분리하지 않고, 하나의 파일/클래스로 작성하는 것을 기본으로 합니다. (단, 복잡도가 높으면 분리 가능)
    
2.  **도메인 로직 구현 시**:
    *   비즈니스 규칙은 반드시 `app/domain/{MainDomain}/domain/{SubDomain}` 내부에 위치해야 합니다.
    *   `application` 레이어에서 로직을 직접 처리하지 말고, `domain` 객체나 서비스에 위임하세요.

3.  **의존성 방향**:
    *   `Infrastructure` -> `Application` -> `Domain` (O)
    *   `Domain` -> `Infrastructure` (X) : 절대 금지 (Port 인터페이스 사용)
    *   `Application` -> `Web/Interface` (X) : 절대 금지
