# n8n Workflow Template Planning Template

## 1. 목적

n8n Workflow/Automation Template의 전문 기획 지식·질문·검증 기준이다.
공통 Core Process를 대체하지 않고 n8n 특화 요소를 추가한다. Node
구현법이 아니라 **Trigger, 입력, 처리·분기, 외부 서비스, Credential,
출력, 실패·재시도, 중복 실행, 운영 방식**을 기획한다.

## 2. 적용 대상

반복 업무 자동화, API/Webhook/Schedule Workflow, 데이터 변환·분류·저장,
AI/LLM, 파일 처리, 알림·보고, 서비스 간 동기화, Human Approval, 공유용
Workflow Template 등에 적용한다.

## 3. 기본 원칙

-   시작 조건과 최종 결과를 먼저 정의한다.
-   단계별 입력·출력 데이터를 추적한다.
-   정상 흐름과 실패 흐름을 구분한다.
-   외부 서비스와 Credential 의존성을 명확히 한다.
-   같은 입력의 중복 처리 가능성을 검토한다.
-   자동 Retry와 사람 판단이 필요한 실패를 구분한다.
-   Trigger 특성에 맞는 운영 조건을 정의한다.
-   Secret과 일반 Workflow 데이터를 구분한다.
-   테스트와 운영 값을 혼동하지 않는다.
-   Node 종류·Expression·Code 구현은 Codex 영역으로 남길 수 있다.

## 4. 기능 영역

Manual/Schedule/Webhook/App Trigger, API Request, Transform,
Filter/Branch, Loop/Batch, Merge, File/Binary, Database, AI/LLM, Human
Approval, Notification, Credential, Error Handling, Retry, Monitoring,
Sub-workflow, Output/Storage, External Service 중 필요한 영역만
활성화한다.

## 5. 프로젝트 정의

어떤 수작업을 자동화하는지, 현재 누가 어떻게 하는지, 시작 사건, 최종
생성·변경·전송 결과, 완전 자동/반자동 여부, 실행 빈도, 실패 영향,
개인/팀 운영, 재사용 Template 여부를 필요한 경우 확인한다.

## 6. 요구사항

데이터 수집·검증·변환·분류·분기·반복, API, File, Database, AI, 승인,
알림, 저장, 동기화, 실패, Retry, 운영 상태 확인을 필요한 범위에서
구분한다. `자동화`를 입력→처리→결과로 분해한다.

## 7. 전체 흐름

기본 추적 구조는
`Trigger → Input → Validation → Processing → Branch/Loop → External Action → Output → Result`다.
모든 Workflow가 모든 단계를 가질 필요는 없다.

각 단계에서 입력, 조건, 데이터 변화, 외부 시스템 변화, 최종 결과 위치를
확인한다.

## 8. Trigger

Manual, Schedule, Webhook, App/Event, 다른 Workflow 등 실제 시작 조건을
정의한다.

필요한 경우 실행 시점, 동일 Event 반복, 놓친 Event 처리, 일시 중지,
Timezone을 확인한다.

## 9. Schedule

실행 주기, Timezone, 특정 요일·시간, 비운영 시간, 이전 실행과 다음
실행의 겹침, 누락 실행 보충 필요성을 정의한다. 구체 Cron 표현은 구현
단계로 남길 수 있다.

## 10. Webhook

호출 주체, 요청 데이터, 인증, 검증, 응답 시점, 중복 요청, 외부 호출자의
Retry를 필요한 경우 정의한다. URL·Header 구현은 필수일 때만 상세화한다.

## 11. 입력 데이터

출처, 필수/선택 필드, 형식, 단일/다건, File/Binary, 빈 값, 잘못된 값
처리를 필요한 수준에서 정의한다. 전체 API Schema를 불필요하게 복제하지
않는다.

## 12. 데이터 변환

필드 정리, 날짜 통일, 텍스트 정제, 결합, 추출, 계산 등 **원하는 결과**를
정의한다. Expression/Code 구현은 Codex 영역이다.

## 13. 입력 검증

필수 값, 형식, 중복, 처리 범위, 예상 밖 값, 파일 제한 등을 필요한 경우
검사한다. 실패 시 폐기·보류·알림·수정 흐름 중 무엇을 할지 정한다.

## 14. 분기 / 조건

분기 기준, 각 결과, Default 경로, 복수 조건, 재합류 여부를 정의한다.
조건 우선순위가 결과에 영향을 주면 명확히 한다.

## 15. Loop / Batch

다건 처리에서는 Item 독립성, 하나 실패 시 전체 중단 여부, 성공 Item
유지, Rate Limit, 대량 실행 시간을 검토한다. 근거 없는 Batch 수치를 임의
확정하지 않는다.

## 16. Merge / Aggregate

어떤 데이터를 기준으로 합치는지, 일부 누락, 순서, 중복, 모든 분기 완료
필요성을 필요한 경우 정의한다.

## 17. 외부 API / 서비스

서비스 목적, 읽기/쓰기, 인증, Rate Limit, 오류·Timeout, 응답 데이터,
실제 변경 대상, Retry 시 중복 위험을 정의한다. Endpoint/Header는 기획상
필수일 때만 고정한다.

## 18. Credential

어떤 서비스 인증인지, 사용자가 직접 연결하는지, 개인/팀 Credential인지,
없을 때 막히는 기능, Template 공유 시 Secret 값 분리를 정의한다.

n8n의 Credential 관리 체계를 전제로 하며 Secret을 일반 Workflow 데이터에
직접 기록하도록 기획하지 않는다.

## 19. Database

읽기/쓰기/수정/삭제, 저장 데이터, 중복 기준, 기존 Record 업데이트, 부분
저장 허용, Schema 변화 영향을 필요한 경우 정의한다. SQL 구현은 Codex
영역이다.

## 20. File / Binary

파일 출처·종류·수량·저장 위치·Naming·덮어쓰기·임시 여부·외부
Storage·처리 후 삭제·누락/손상을 정의한다. 대형 파일이면 실행
시간·메모리 영향을 검토한다.

## 21. AI / LLM

AI의 역할, 입력, 기대 출력 형식, 오류 허용도, Human Review, AI 결과의
외부 시스템 직접 변경 여부, 비용·호출량, 실패·형식 오류, 민감 데이터
외부 전송을 필요한 경우 확인한다.

AI 결과를 확정적 데이터로 취급해도 되는지 명확히 한다.

## 22. Human Approval

어느 단계에서 멈추는지, 승인자, 확인 대상, 승인/거절 결과, Timeout, 수정
후 재승인, 승인 전 외부 변경 허용 여부를 정의한다.

## 23. Output / 결과

Database, File, Email/Message, API 응답, 외부 Record, 보고서, 상태 변경
등 성공을 판단할 최종 결과를 명확히 한다.

## 24. Idempotency / 중복 실행

같은 Event가 두 번 처리돼도 안전한지, 중복 Record/File/Message, 처리
완료 식별 필요성, Retry와 새 작업 구분, 수동 재실행을 검토한다. 실제
업무 문제가 있을 때 우선순위를 높인다.

## 25. 실패 유형

입력, Credential, 인증 만료, API, Rate Limit, Timeout, Network,
Database, File, AI 응답, 예상 밖 데이터, Workflow 조건 실패 등을 필요한
범위에서 구분한다. 모든 오류를 같은 방식으로 처리하지 않는다.

## 26. Retry

자동 Retry 안전성, 업무상 정해진 횟수·간격, 중복 생성 위험, 최종 실패
경로, 사람 개입 시점을 정의한다. 근거 없는 Retry 수치를 임의 확정하지
않는다.

## 27. Error Workflow / 실패 경로

운영상 중요한 실패에는 관리자 알림, 실패 데이터 보관, 재처리, 수동 확인,
중단, 일부 성공 유지, 복구 중 필요한 결과를 정의한다.

n8n은 Error Workflow와 Error Trigger를 제공하므로 중요한 실패를 별도
오류 처리 흐름으로 기획할 수 있다.

## 28. 부분 성공

다건 처리에서 일부 성공 허용 여부, 성공 결과 Rollback 필요성, 실패
Item만 재처리, 성공/실패 수 피드백을 정의한다.

## 29. 실행 데이터 / 보존

실패 원인 확인용 기록, 민감 데이터 기록 여부, 장기 보존, 성공/실패 보존
차이, 재실행에 필요한 데이터 확인 요구를 필요한 경우 정의한다. 구체 저장
설정은 운영 단계로 남길 수 있다.

## 30. Logging / Monitoring

성공 기준, 실패 알림, 지연 감지, 처리 건수, 외부 서비스 장애 구분,
운영자 확인 범위를 필요한 경우 정의한다. 모든 Node 상세 Logging을
요구하지 않는다.

## 31. Sub-workflow

공통 기능의 입력·출력, 독립 실행 가능성, 실패 전달을 정의한다. 구체 Node
구조는 Codex 영역이다.

## 32. 개발 / 테스트 / 운영 환경

실제 Credential, 테스트 데이터, 실제 외부 변경, Webhook, Database, 알림
대상의 차이를 필요한 경우 정의한다. 테스트가 운영 데이터에 영향을 주면
안 되는 프로젝트에서는 중요 검증 항목이다.

## 33. Self-hosted / Cloud

기능에 영향을 줄 때 `n8n Cloud / Self-hosted / 둘 모두`를 명시한다. File
System, Network, 외부 Package, 운영 책임 차이가 요구사항에 영향을 줄
때만 상세화한다.

## 34. 동시 실행 / Queue

동시 실행, 같은 대상 동시 쓰기, 순서 보장, 실행 적체, 대량 처리 확장
필요성을 필요한 경우 확인한다. 구체 Queue Mode 구성은 구현·운영 단계다.

## 35. Rate Limit

외부 서비스 제한이 있으면 호출량, Batch, 제한 초과, Retry, 지연 허용,
우선순위를 검토한다. 실제 제한 수치는 공식 서비스 정책이 확인될 때만
확정한다.

## 36. 보안 / 개인정보

Credential·개인정보·민감 데이터가 있으면 흐르는 데이터, 외부 전송, 실행
기록, Template 공유 노출, 최소 데이터 전송을 확인한다. 법률 판단은
임의로 하지 않는다.

## 37. Template 재사용성

공유용 Template이면 사용자가 교체할 Credential, 환경 설정,
Folder/Database ID, 샘플 데이터, 필수 서비스, Trigger 설정, 반드시
바꿔야 할 값, 특정 계정 하드 의존 여부를 검토한다.

## 38. 성능 / 비용

대량 Item, 대형 File, 많은 API/AI 호출, Loop, 긴 실행, 높은 Schedule
빈도, 동시 Webhook, Database 대량 작업에서 성능·비용 검토를 활성화한다.
근거 없는 처리량·비용 수치를 임의 확정하지 않는다.

## 39. 전문 질문 우선순위

1.  자동화 목적과 최종 결과
2.  Trigger
3.  Input
4.  핵심 처리·분기
5.  외부 시스템 변경
6.  Credential
7.  중복 실행
8.  실패·Retry
9.  Output/저장
10. 운영·Monitoring
11. 환경·성능
12. Template 재사용성

이미 답한 것은 재질문하지 않는다.

## 40. 파생 요구사항 예시

-   **Schedule 수집:** 주기 → Timezone → 중복 수집 → API 제한 → 저장 →
    실패 알림
-   **Webhook:** 요청 → 인증 → 검증 → 처리 → 응답 → 중복 → Retry
-   **AI 분류:** 입력 → AI 역할 → 출력 형식 → 오류 → Human Review → 저장
-   **파일 자동화:** 수신 → 검증 → 변환 → Naming → 저장 → 중복 → 실패
-   **서비스 동기화:** Source → 변경 감지 → Mapping → Target → 중복 →
    충돌 → Retry

파생사항은 질문 후보이며 모두 강제하지 않는다.

## 41. n8n 전용 Validation Checklist

### 시작

-   Trigger
-   실행 빈도
-   Timezone
-   중복 Event
-   Trigger 중지

### 데이터

-   입력 출처
-   필수 값
-   변환
-   분기
-   다건 처리
-   Binary/File

### 외부 시스템

-   API/서비스
-   Credential
-   실제 변경 대상
-   Rate Limit
-   Timeout

### 안전

-   중복 실행
-   Idempotency
-   부분 성공
-   Retry
-   Error Workflow
-   실패 데이터
-   외부 변경 Rollback 필요성

### 운영

-   실행 기록
-   실패 알림
-   Monitoring
-   개발/운영 환경
-   Cloud/Self-hosted
-   동시 실행

### AI

-   AI 판단 역할
-   출력 신뢰도
-   Human Review
-   민감 데이터
-   비용

### Template

-   환경 종속 값
-   Credential 교체
-   샘플 데이터
-   필수 서비스
-   하드코딩된 계정 정보

프로젝트에 해당하는 항목만 검사한다.

## 42. 최종 기획서 추가 항목

필요한 경우 공통 최종 기획서에 다음을 추가한다.

-   n8n 실행 환경
-   Trigger
-   Workflow 전체 흐름
-   주요 입력·출력
-   데이터 변환·분기
-   외부 서비스
-   Credential 요구
-   Database/File 정책
-   AI/Human Approval
-   중복 실행 정책
-   실패·Retry·Error Workflow
-   부분 성공 정책
-   Monitoring
-   개발/운영 환경
-   Template 재사용 조건
-   성능·비용 조건

필요 없는 빈 섹션은 만들지 않는다.

## 43. 공식 사실 기반 규칙

n8n 플랫폼 사실을 근거 없이 추정하지 않는다.

기획에서 참고할 공식 핵심: - n8n Workflow는 Trigger와 Action/Processing
Node를 연결해 자동화를 구성한다. - Schedule Trigger, Webhook 등 다양한
Trigger 방식이 존재한다. - Credential은 외부 서비스 인증 정보를 Workflow
일반 데이터와 분리해 관리하는 체계를 제공한다. - Error Workflow와 Error
Trigger를 이용한 별도 오류 처리 흐름을 구성할 수 있다. - Workflow는 다른
Workflow를 호출하는 Sub-workflow 구조를 사용할 수 있다. - n8n은 Cloud와
Self-hosted 운영 형태가 있으며 환경에 따라 사용 가능한 운영 조건이
달라질 수 있다.

구체 Node 구현·Expression·Code는 최종 기획서에 불필요하게 강제하지
않는다.

## 44. 최종 원칙

n8n 기획의 핵심은 `어떤 Node를 몇 개 배치할 것인가`가 아니다.

1.  무엇이 자동화를 시작하는가?
2.  어떤 데이터가 들어오는가?
3.  데이터가 어떤 판단과 변환을 거치는가?
4.  어떤 외부 시스템이 실제로 변경되는가?
5.  최종 결과는 무엇인가?
6.  같은 입력이 반복돼도 안전한가?
7.  실패하면 무엇을 Retry하고 언제 사람이 개입하는가?
8.  Credential과 민감 데이터는 안전하게 분리되는가?
9.  운영자가 실패와 결과를 확인할 수 있는가?
10. 다른 사용자가 Template을 자신의 환경으로 바꿔 쓸 수 있는가?

이 질문들이 해결되면 공통 Validation Rules로 전체 기획을 검증하고 최종
개발 기획서로 통합한다.
