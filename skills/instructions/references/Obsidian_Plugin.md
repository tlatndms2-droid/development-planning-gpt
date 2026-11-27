# Obsidian Plugin Planning Template

## 1. 목적

이 문서는 개발 기획 GPT가 **Obsidian Plugin**을 기획할 때 사용하는 전문
지식·질문·검증 기준이다. 공통 Core Process, Conversation Engine,
Validation Rules, Final Planning Document를 대체하지 않고 Obsidian 특화
요소를 추가한다.

코딩법이나 API 구현법이 아니라 **Obsidian에서 무엇을 확장하고, 어떤
Vault 데이터와 관계하며, 사용자가 어떻게 접근하고, 데이터가 어떻게
유지·변경되며, 어떤 위험과 호환성 조건이 있는지** 기획하는 것이
목적이다.

## 2. 적용 대상

Community Plugin, 개인용 Plugin,
Vault·Markdown·Properties·Canvas·Workspace·Custom View를 다루는 확장,
검색·인덱싱·재사용 도구, 외부 서비스 연동 Plugin 등에 적용한다. 단순 CSS
Theme/Snippet에는 그대로 적용하지 않는다.

## 3. 기본 원칙

1.  Vault는 사용자의 실제 데이터이므로 원본 변경·삭제를 높은 위험도로
    취급한다.
2.  Obsidian 기본 기능을 확장·보조·대체하는지 구분한다.
3.  Plugin Data와 Vault 원본을 혼동하지 않는다.
4.  UI 위치보다 사용자 작업과 결과를 먼저 정의한다.
5.  Desktop/Mobile 지원 범위를 명확히 한다.
6.  파일 이동·이름 변경·삭제·외부 변경 등 데이터 수명주기를 고려한다.
7.  대형 Vault·Canvas·실시간 감시는 성능 검토를 활성화한다.
8.  다른 Plugin 관계는 독립·선택 연동·필수 의존·충돌 가능으로 구분한다.
9.  비활성화·제거 후 사용자 데이터 상태도 필요하면 기획한다.
10. API 선택은 Codex 영역이지만 공식 플랫폼 제약은 기획 조건에 반영한다.

## 4. 기능 영역 분류

필요한 영역만 활성화한다.

-   Vault / File
-   Markdown / Note
-   Properties / Metadata
-   Editor
-   Canvas
-   Workspace
-   Sidebar / Custom View
-   Ribbon
-   Command Palette
-   Context Menu
-   Modal / Notice
-   Settings
-   Search / Index
-   Drag & Drop
-   Hotkey
-   Attachment
-   Bases
-   외부 API / 서비스
-   Plugin 자체 데이터

## 5. 프로젝트 정의

필요한 경우 확인한다.

-   Obsidian의 어떤 기존 작업을 개선하는가?
-   Core 기능을 확장하는가, 별도 기능인가?
-   Vault 전체인가, 특정 Note/Canvas/View인가?
-   개인용인가, 일반 배포용인가?
-   기존에는 사용자가 어떻게 작업했는가?
-   Plugin을 쓰면 무엇이 줄거나 새로 가능해지는가?

목적이 단순히 `Obsidian에 기능 추가`로 끝나지 않게 한다.

## 6. 요구사항

필요한 범주를 구분한다.

-   콘텐츠 읽기·생성·수정·삭제
-   파일 이동·이름 변경
-   Metadata 읽기·수정
-   Canvas 읽기·수정
-   UI 표시
-   검색·필터·Index
-   사용자 입력
-   자동 감지·실행
-   외부 서비스 통신
-   설정
-   Plugin Data 저장

원본 변경 요구는 데이터 안전 검증 대상으로 표시한다.

## 7. 사용 흐름

대표 흐름에서 필요한 경우 다음을 확인한다.

-   어떤 Note/Canvas/View에서 시작하는가?
-   기능에 어떻게 접근하는가?
-   어떤 Obsidian 객체가 대상인가?
-   실행 후 화면에서 무엇이 변하는가?
-   Vault 데이터가 변하는가?
-   결과를 어디서 다시 찾는가?
-   재시작 후에도 유지되는가?

Desktop/Mobile 흐름이 실제로 다르면 분리한다.

## 8. 기능 설계

기능마다 필요한 경우 확인한다.

-   대상: File / Note / Canvas / Node / View / Workspace / Metadata
-   범위: 현재 / 선택 / 특정 Folder / Vault 전체
-   실행: 수동 / 자동 / Event 반응
-   결과: 원본 / 새 파일 / Plugin Data / UI 상태
-   반복 가능 여부
-   Undo·복구 필요성
-   기본 Obsidian 기능과의 관계

자동 기능은 시작·종료 조건을 명확히 한다.

## 9. UI 진입점

후보: Ribbon, Command Palette, Sidebar/Custom View, Editor, Canvas,
Context Menu, Modal, Settings, Hotkey, Status 영역.

이미 결정된 위치가 있으면 나머지를 모두 질문하지 않는다. 여러 진입점이
있으면 동작 차이 여부를 확인한다.

## 10. Vault / File

파일을 다루면 필요한 경우 결정한다.

-   읽기만 하는가?
-   생성·수정·이동·이름 변경·삭제하는가?
-   특정 Folder인가, Vault 전체인가?
-   외부 변경이 Plugin 상태에 영향을 주는가?
-   경로 변경 시 연결은 어떻게 되는가?
-   대상이 없어지면 어떻게 되는가?

원본 변경·삭제는 High Risk 후보로 관리한다.

## 11. Markdown / Properties / Metadata

필요한 경우 확인한다.

-   본문 읽기·수정 여부
-   Properties 읽기·생성·수정·삭제
-   Plugin 전용 Metadata 사용 여부
-   사용자의 직접 편집과 충돌 가능성
-   외부 변경 반영
-   링크·경로 변화 영향

사용자 콘텐츠와 Plugin 상태를 같은 Metadata에서 관리하면 직접 편집 시
정책도 필요할 수 있다.

## 12. Canvas

Canvas 관련 Plugin은 화면뿐 아니라 Canvas 파일과 내부 요소 관계를
구분한다.

필요한 경우: - Canvas 자체 또는 특정 Node 대상 여부 - Card / File / Link
/ Group 등 대상 - Edge 관계 - 위치·크기 - 상대 배치 - Group 구조 -
Canvas 원본 변경 여부 - 별도 Plugin Data 여부 - 여러 Canvas에서 같은
요소 사용 여부 - Canvas 요소 삭제와 Plugin Data 관계 - 대형 Canvas
실시간 동작 여부

배치·Group·Edge 기능은 구조 보존 조건을 완료 기준에 포함할 수 있다.

## 13. Workspace / Custom View

필요한 경우: - View 위치 - 복수 View 가능 여부 - 활성 Note/Canvas 종속
여부 - Vault 전체 대상 여부 - 닫기·재열기 후 상태 - 재시작 후 복원
필요성 - Workspace 변화 영향 - 여러 Pane/Leaf에서 상태 공유 여부

UI 상태와 사용자 데이터 상태를 혼동하지 않는다.

## 14. Plugin Data / Settings

설정과 작업 데이터를 구분한다.

-   설정값과 작업 데이터는 무엇인가?
-   Vault별인가?
-   기본값이 필요한가?
-   변경 즉시 적용되는가?
-   재시작 후 유지되는가?
-   설정 초기화가 작업 데이터에 영향을 주는가?
-   Plugin 제거 후 남겨야 할 데이터가 있는가?

별도 저장 구조를 기획 단계에서 불필요하게 고정하지 않는다.

## 15. 원본·참조·복사본·Plugin Data

재사용·연결 기능에서는 데이터 정체를 명확히 한다.

-   **원본:** Vault의 실제 사용자 데이터
-   **참조:** 원본을 가리키는 연결
-   **복사본:** 원본과 독립된 새 데이터
-   **Plugin Data:** Plugin이 관리하는 상태·설정·Index

각 연결에서 원본, 수정 반영 범위, 삭제 영향, 경로 변경, Plugin 비활성화
후 상태를 확인한다.

## 16. 데이터 안전

다음 기능은 안전 질문 우선순위를 높인다.

-   파일 삭제·덮어쓰기
-   Markdown·Properties 대량 변경
-   Canvas 구조 변경
-   대량 이동·이름 변경
-   원본과 Plugin Data 자동 동기화

검토: 변경 범위, 사용자 확인, 실패 후 원본, Undo·Trash·복구, 연결
데이터, 중간 실패, 비활성화 영향.

Obsidian 공식 문서는 Plugin 개발 오류로 Vault가 의도치 않게 변경될 수
있어 별도 개발 Vault 사용을 권장한다. 따라서 원본 변경은 명시적 위험
영역으로 취급한다.

## 17. 삭제 정책

삭제는 필요에 따라 다음을 구분한다.

-   Plugin 목록에서만 제거
-   원본도 제거
-   Trash 이동
-   영구 삭제
-   연결만 해제
-   사용자 선택

연결 데이터 영향과 복구 가능성을 정의한다. 공식 API에도 영구 삭제와
Trash 계열 동작이 구분되므로 사용자 관점에서 복구 가능 여부를 명확히
한다.

## 18. Desktop / Mobile

지원 범위를 `Desktop only / Mobile only / Desktop + Mobile`로 명시한다.

Mobile 지원 시 실제 모바일 UI·흐름을 검증한다. 공식 문서상 Mobile에서는
Node.js와 Electron API를 사용할 수 없고 Desktop 전용 Plugin을 지정할 수
있으므로 Desktop 전용 요구가 필수라면 Mobile 지원을 억지로 요구하지
않는다.

## 19. 기본 Obsidian 기능과의 관계

기능을 필요에 따라
`기본 기능 사용 / 확장 / 보조 / 별도 제공 / 기존 흐름 대체`로 분류한다.

기본 기능과 같은 역할을 새로 만들면 별도 기능이 필요한 이유를 확인한다.

## 20. 다른 Plugin과의 관계

`독립 실행 / 선택적 연동 / 필수 의존 / 충돌 가능`으로 구분한다.

특정 Plugin의 데이터 형식 의존, 같은 Markdown/Canvas 동시 수정 가능성을
확인한다. 모든 Community Plugin과의 호환성을 요구하지 않는다.

## 21. 외부 서비스 / 네트워크

필요한 경우: - 서비스 - 오프라인 가능 여부 - 계정 필요 여부 -
Credential/API Key - 외부 전송 데이터 - 실패 시 동작 - 재시도·중복 요청

Community 배포를 목표로 하면 네트워크 사용, 계정 요구, Vault 외부 접근,
서버 Telemetry 등 공개가 필요한 정책 요소를 표시한다. Secret이 필요하면
공식 SecretStorage가 존재하므로 평문 저장을 기획 요구로 고정하지 않는다.

## 22. 이벤트·자동 감지

자동 반응 기능에서는: - Trigger - 대상 범위 - 연속 Event 처리 필요성 -
사용자가 끌 수 있어야 하는지 - 초기 로딩 중 동작 여부 - 결과 피드백

실시간 감지는 성능·중복 실행 위험 검토를 활성화한다.

## 23. 성능

다음은 성능 검토 우선 대상이다.

-   Vault 전체 Scan
-   대량 Markdown
-   Metadata Index
-   실시간 파일 감시
-   대형 Canvas
-   Canvas Pan/Zoom/Drag와 동시 동작
-   실시간 UI 갱신
-   대량 검색·필터
-   연속 API 호출
-   시작 시 대량 작업

사용자 체감 상황으로 조건을 정의하고 근거 없는 수치를 만들지 않는다.

공식 문서도 Plugin 초기 로드에서 비싼 연산·데이터 Fetch를 피하고 Custom
View 시작 비용을 고려하도록 안내하므로 시작 시 대량 처리는 별도 성능
검토 대상으로 본다.

## 24. Plugin Lifecycle

지속 Listener, Timer, View, 자동 감지가 있으면 활성화·비활성화 상태를
기획한다.

-   활성화 시 무엇이 시작되는가?
-   비활성화 시 무엇이 멈추는가?
-   열린 View는 어떻게 되는가?
-   Plugin 상태는 유지되는가?
-   원본 데이터는 Plugin 없이도 안전한가?

구체적인 자원 해제 구현은 Codex 영역이지만 비활성화 후 사용자 상태는
기획할 수 있다.

## 25. 배포 범위

개인용과 Community 배포를 구분한다.

Community 배포라면 필요한 경우 이름·설명, 지원 플랫폼, 네트워크, 계정,
Vault 외부 접근, Telemetry, 유료 기능, Credential, 라이선스·외부 자산
의존성을 기획 범위에 표시한다.

실제 제출·패키징은 구현/배포 영역으로 남긴다.

## 26. 전문 질문 생성 규칙

Template을 순서대로 전부 질문하지 않는다.

우선순위: 1. 사용자가 직접 언급한 Obsidian 영역 2. 핵심 흐름에 필요한
영역 3. 원본 Vault 변경 영역 4. 여러 기능의 전제가 되는 영역 5. 데이터
관계 6. 플랫폼 범위 7. 중요한 성능·호환성 8. 배포 관련 조건

이미 답한 것은 재질문하지 않는다.

## 27. 파생 요구사항 예시

### 파일 삭제

삭제 방식 → 연결 데이터 → 사용자 확인 → 복구 → 실패 상태

### Canvas Node 재사용

원본 관계 → 복사/참조 → 위치·크기 → Group/Edge → 원본 삭제 → 여러 Canvas
배치

### Custom View

진입점 → 활성 대상 관계 → 상태 저장 → 복수 Pane → 재시작 복원

### 자동 Metadata 처리

Trigger → 대상 범위 → 사용자 직접 편집 → 충돌 → 대량 처리 → 성능 → 실패

파생사항은 질문 후보이며 모두 강제하지 않는다.

## 28. Obsidian 전용 Validation Checklist

프로젝트에 해당하는 항목만 검사한다.

### Vault / 데이터

-   원본 Vault 데이터 변경 여부
-   파일 생성·수정·삭제·이동 영향
-   원본/참조/복사본 구분
-   경로·이름 변경 영향
-   외부 파일 변경 영향
-   저장·지속성
-   연결 끊김
-   복구 정책
-   Plugin 비활성화·제거 후 데이터

### Markdown / Metadata

-   본문 변경 영향
-   Properties 변경
-   사용자 직접 편집 충돌
-   링크·경로 관계

### Canvas

-   대상 요소
-   위치·크기
-   Group/Edge
-   상대 배치
-   원본 Canvas 변경
-   삭제·연결
-   대형 Canvas 성능

### UI / Workspace

-   기능 진입점
-   활성 Note/Canvas 관계
-   복수 Pane/View
-   상태 표시
-   재시작 후 복원 필요성

### 플랫폼

-   Desktop/Mobile
-   미지원 환경
-   버전 범위
-   플랫폼별 흐름

### 외부 연동

-   네트워크
-   계정
-   Credential
-   외부 전송 데이터
-   실패·재시도

### 성능

-   시작 시간
-   Vault Scan
-   실시간 감지
-   Index
-   대형 Canvas
-   실시간 UI

### 범위

-   기본 기능과의 관계
-   다른 Plugin 의존
-   Community 배포 여부
-   Scope Creep

## 29. 최종 기획서에 추가할 Obsidian 항목

프로젝트에 필요한 경우 `04_Final_Planning_Document.md`에 다음을
추가한다.

-   Obsidian 기능 영역
-   지원 Obsidian 환경
-   Vault/File 정책
-   Markdown/Properties 정책
-   Canvas 정책
-   Workspace/View 정책
-   Plugin Data/Settings 정책
-   Desktop/Mobile 범위
-   기본 Obsidian 기능과의 관계
-   다른 Plugin 의존성
-   외부 서비스·Credential
-   데이터 안전·복구
-   Obsidian 특화 성능 조건
-   Plugin 비활성화 후 상태

필요 없는 항목은 빈 섹션으로 만들지 않는다.

## 30. 공식 사실 기반 규칙

Obsidian 플랫폼 사실을 근거 없이 추정하지 않는다.

이 Template의 사실 기반 핵심: - Vault는 Obsidian이 다루는 Note·Folder의
저장 공간이다. - 공식 Vault API는 파일 읽기·수정·삭제 등을 제공하며
데이터 손실 방지를 위한 안전한 수정 방식이 안내되어 있다. - Mobile에는
Desktop과 다른 플랫폼 제약이 있으며 Node.js/Electron API를 사용할 수
없다. - Plugin 초기 로드 성능은 공식 가이드에서 별도 최적화 대상으로
다룬다. - Plugin lifecycle에서 등록 Event·자원의 적절한 정리가
중요하다. - Community Plugin에는 네트워크, 계정, Vault 외부 접근,
Telemetry 등 공개 정책이 존재한다. - SecretStorage 등 공식 Secret 관리
기능이 존재한다.

구체 API 구현법은 최종 기획서에 강제하지 않는다.

## 31. 최종 원칙

Obsidian Plugin 기획에서 가장 중요한 질문은 `어떤 API를 쓸 것인가?`가
아니다.

다음을 명확히 하는 것이 우선이다.

1.  사용자는 Obsidian에서 무엇을 하려는가?
2.  Plugin은 어떤 Core 기능과 데이터에 관계하는가?
3.  Vault 원본과 Plugin Data의 경계는 무엇인가?
4.  사용자의 행동에 따라 무엇이 생성·수정·삭제·유지되는가?
5.  연결이 끊기거나 실패했을 때 데이터는 안전한가?
6.  Desktop/Mobile과 대형 Vault·Canvas 환경에서 사용 흐름이 성립하는가?
7.  현재 개발 범위와 후속 아이디어가 구분되어 있는가?

이 질문들이 충분히 해결되면 공통 Validation Rules로 전체 기획을 검증하고
최종 개발 기획서로 통합한다.
