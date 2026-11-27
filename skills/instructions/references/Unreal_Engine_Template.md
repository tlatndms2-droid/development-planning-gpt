# Unreal Engine Template Planning Template

## 1. 목적

Unreal Engine Project/System Template의 전문 기획 지식·질문·검증
기준이다. 공통 Core Process를 대체하지 않고 Unreal 특화 요소를 추가한다.
Blueprint/C++ 구현법이 아니라 **Editor/Runtime 경계, Level·Actor·Asset
관계, 입력, 상태, 저장, 의존성, 재사용성, 플랫폼과 성능**을 기획한다.

## 2. 적용 대상

Project Template, Gameplay 기반 시작 프로젝트, Environment/Level
Template, Character/Interaction Template, Blueprint 중심 System
Template, 게임·영상·Virtual Production 시작 프로젝트, 여러 프로젝트에서
재사용할 Asset/System 묶음 등에 적용한다.

## 3. 기본 원칙

-   Editor 전용과 Runtime 기능을 구분한다.
-   Level, Actor, Component, Asset, Data의 관계를 명확히 한다.
-   Template의 핵심은 재사용 가능한 시작 구조일 수 있음을 고려한다.
-   Blueprint/C++ 비율을 사용자가 요구하지 않았다면 임의 확정하지
    않는다.
-   입력과 사용자 행동이 상태 변화에 어떻게 연결되는지 정의한다.
-   Asset·Plugin·Project Settings 의존성을 추적한다.
-   Runtime 상태와 Editor 제작 데이터를 구분한다.
-   Target Platform과 성능 목표를 확인한다.
-   Migration/재사용이 목적이면 특정 Level·Asset에 대한 과도한 의존성을
    검토한다.

## 4. 기능 영역

Project/Template Structure, Level/World, Actor/Component,
Pawn/Character, Controller, GameMode/GameState, Input, Camera,
Interaction, UI/UMG, Data, Save, Asset/Content, Material/Niagara/Audio,
Animation, AI, Physics/Collision, Navigation, Sequencer, Editor Tool,
Packaging/Platform, 외부 Plugin/Service 중 필요한 영역만 활성화한다.

## 5. 프로젝트 정의

필요한 경우 확인한다. - 어떤 종류의 프로젝트 시작점인가? -
개발자·아티스트·레벨 디자이너 중 주요 사용자는? - 어떤 반복
설정·시스템을 미리 제공하는가? - 샘플 콘텐츠인가 실제 제작 기반인가? -
Runtime과 Editor Workflow 중 무엇이 핵심인가? - 다른 프로젝트로
재사용·Migration해야 하는가? - 최소 무엇이 준비되어야 Template 가치가
생기는가?

## 6. 요구사항

Level, Actor, Character, Input, Interaction, Camera, UI, Runtime 상태,
Save/Load, Data-driven 설정, Asset, Editor Workflow, Plugin, Platform,
Packaging, 샘플 콘텐츠, 사용자 커스터마이징을 필요한 범위에서 구분한다.
Template 필수 기반과 예시용 콘텐츠를 분리한다.

## 7. 사용자 흐름

필요하면 두 흐름을 분리한다.

**제작자:** Template 시작 → 설정 변경 → Asset 교체·추가 → Level 제작 →
기능 확장 → 실행/패키징

**Runtime 사용자:** 실행 → 입력 → Gameplay/Interaction → 상태 변화 → UI
피드백 → 저장/종료

프로젝트 성격에 해당하는 흐름만 사용한다.

## 8. Editor / Runtime 경계

각 기능을
`Editor only / Runtime only / Editor에서 설정 후 Runtime 사용 / 둘 모두`로
구분한다. Editor 제작 보조 기능이 패키징 결과의 불필요한 Runtime
의존성이 되지 않게 기획한다.

## 9. Level / World

기본·샘플 Level, 복수 Map, Level 이동, 대형 World 요구, 필수 배치 Actor,
Level 교체 후 핵심 시스템 유지 필요성을 확인한다. 특정 샘플 Level에만
시스템이 암묵적으로 의존하지 않는지 검증한다.

## 10. Actor / Component

구체 Class 분할보다 사용자 관점에서 어떤 대상이 기능을 가지는지,
배치/Runtime 생성 여부, 여러 대상 재사용, 기능 부착·제거 경험, Actor
삭제 영향, 다른 Actor 참조 관계를 정의한다.

## 11. Character / Pawn / Controller

필요하면 조종 대상, Character/Pawn 교체, 입력 종속성, Controller 변경,
Spawn/Respawn, Multiplayer 범위를 확인한다. Multiplayer가 제외라면
Replication 질문을 활성화하지 않는다.

## 12. Input

사용자 행동, Keyboard/Mouse·Gamepad·Touch 등 장치, 상황별 입력 Context,
Key Mapping 변경 필요, UI와 Gameplay 입력 충돌, 자동 시스템에서의 동작을
필요한 수준에서 정의한다. 구체 Input Asset 구현은 Codex 영역이다.

## 13. Interaction

상호작용 주체·대상, 가능 여부 표시, 거리·시야·Collision 조건, 입력 후
상태 변화, 취소·반복, 여러 대상 우선순위를 필요한 경우 정의한다.

## 14. Camera

1인칭/3인칭/고정/자유, Camera 전환, 조작, Collision, Cinematic 전환,
Pawn 관계, Template 사용자의 교체 가능성을 필요한 경우 검토한다.

## 15. UI / UMG

HUD/Menu, 상태 표시, Prompt, Settings, 프로젝트 특화 UI, 입력 장치
Navigation, 해상도/비율, Gameplay 상태와 UI 관계를 정의한다. UI와 실제
상태가 서로 다른 진실 원천을 갖지 않도록 한다.

## 16. Gameplay 상태

상태의 수명을 구분한다. - 현재 Session만 - Level 전환 후 유지 - 실행
종료 후 저장 - Player별 - World 전체

어디에 구현할지는 Codex가 판단할 수 있지만 **얼마나 오래 살아야 하는
상태인지**는 기획한다.

## 17. Save / Persistence

저장 대상, 저장 시점, 자동/수동, Slot, Level 전환, 버전 호환 필요, 실패
피드백을 정의한다. SaveGame 구현 세부는 Codex 영역이다.

## 18. Data-driven 구성

사용자가 코드를 수정하지 않고 Character, Item, Interaction, Environment
Preset, Gameplay Parameter 등을 교체·추가해야 한다면 데이터 기반 설정
필요성을 검토한다. Data Asset/Data Table 등 구체 형식보다 **무엇을 쉽게
바꿀 수 있어야 하는가**를 먼저 정의한다.

## 19. Asset / Content

Template 필수 Asset, 샘플 Asset, 교체 대상, 외부 Asset, Plugin Content,
Folder/Naming 필요성, 삭제 가능한 예제, Migration 시 함께 이동할 Asset을
필요한 경우 정의한다.

## 20. Asset 의존성

필수·선택·외부 Plugin·샘플 전용 의존성을 구분하고 제거 시 깨지는 기능을
확인한다. 핵심 기능이 불필요한 샘플 Asset에 의존하지 않는지 검증한다.

## 21. Blueprint / C++ 경계

사용자가 특정 방식을 요구하지 않았다면 Blueprint-only/C++ 중심을 임의
확정하지 않는다. 대신 Blueprint에서 수정해야 할 요소, 코드 없이 바꿔야
할 설정, 성능·Engine-level 확장 요구, 외부 확장 필요성을 기획한다.

## 22. Physics / Collision

Collision이 Gameplay 조건인지, Overlap/Hit 반응, Physics, Character
충돌, Interaction Trace, 사용자 변경 필요성을 정의한다. 구체 Channel
설정은 기능 성립에 필수일 때만 고정한다.

## 23. AI / Navigation

AI 목적, Spawn, 이동, Target, 상태 변화, Navigation, Player Interaction,
경로 실패, 규모를 필요한 범위에서 정의한다. Behavior Tree 등 구현 도구는
자동 확정하지 않는다.

## 24. Animation

상태별 Animation, Character 교체 시 재사용, Root Motion의 사용자 경험
영향, Interaction 동기화, Asset 의존성을 필요한 경우 정의한다. Animation
Blueprint 구조는 구현 단계로 남길 수 있다.

## 25. Material / Niagara / Audio

필수 효과와 샘플 효과, 교체 가능성, Runtime Parameter, Platform 성능
영향, 외부 Asset 의존을 필요한 경우 검토한다.

## 26. Sequencer / Cinematics

영상·Virtual Production이면 기본 Sequence, Camera, Gameplay 관계,
Runtime 재생, 교체 Asset, Render Pipeline 관계를 필요한 경우 정의한다.
샘플과 필수 구조를 구분한다.

## 27. Editor Tool

Editor 제작 도구는 사용자, 실행 위치, 수정 Asset/Actor, Batch 여부,
Undo, Runtime 결과, 패키징 필요 여부를 정의한다. Editor 전용과 Runtime
기능을 혼합하지 않는다.

## 28. Project Settings

Input, Collision, Rendering, Plugin, Target Platform 등 기능 성립에
필수인 Project Settings만 제약으로 기록한다. 모든 설정값을 기획서에
복제하지 않는다.

## 29. Plugin 의존성

Engine 기본, 활성화 필요 Plugin, 선택 Plugin, Third-party Plugin으로
구분한다. 별도 설치, 버전 의존, Plugin 부재 시 핵심 기능 상태를
확인한다.

## 30. Migration / 재사용성

다른 프로젝트 재사용이 목표면 중요 검증 영역이다.

-   함께 이동할 Folder/Asset/System
-   특정 Level 의존
-   Project Settings 의존
-   외부 Plugin
-   샘플 제거 후 작동
-   프로젝트명·경로 하드 의존성
-   사용자가 교체해야 할 지점

구체 Migration 절차는 사용 문서/구현 단계에서 작성할 수 있다.

## 31. Target Platform

Windows, macOS, Linux, Console, Mobile, VR/XR 등 실제 지원 범위만
명시한다. 플랫폼 추가 시 Input, UI, 성능, Rendering, Packaging 요구를
재검토한다.

## 32. 성능

대형 World, 다수 Actor, 반복 Runtime 작업, 고비용 Material/Niagara, 다수
AI, Runtime Spawn, 대형 UI, Streaming, Mobile/VR, 고해상도 Cinematic
등에서 성능 검토를 활성화한다.

`최적화`라는 추상 표현보다 사용 조건과 Target Platform을 기준으로
작성하고 근거 없는 FPS·메모리 수치를 만들지 않는다.

## 33. Multiplayer

사용자가 요구할 때만 활성화한다. Player 수, Server/Client 역할, 공유
상태, Player별 상태, Join/Leave, 사용자 관점에서 동기화돼야 할 결과,
Save 관계를 정의한다. RPC/Replication 구현은 Codex 영역이다.

## 34. 버전 / 호환성

최소 Unreal 버전, 지원 범위, 특정 Engine 기능, Plugin 버전, 기존
프로젝트, Template 업데이트 후 사용자 수정 보존 기대를 필요한 경우
정의한다. 광범위 버전 지원이 범위를 키우면 Scope 결정으로 연결한다.

## 35. 배포 형태

결과물을 내부 시작 프로젝트, 복제 가능한 Project Template,
Content/System Pack, Plugin 동반 Template, 샘플 프로젝트 등으로
구분한다.

Fab/Marketplace 배포가 목표면 라이선스, 외부 Asset, 문서화, 샘플 콘텐츠,
의존성 공개 필요성을 기획 범위에 표시할 수 있다. 제출·패키징은 개발/배포
단계다.

## 36. 전문 질문 우선순위

1.  Template의 실제 사용 목적
2.  제작자/Runtime Workflow
3.  Editor/Runtime 경계
4.  Level/Actor/핵심 System 관계
5.  Input/Interaction
6.  상태 수명과 Save
7.  Asset/Plugin 의존성
8.  Migration/재사용
9.  Target Platform
10. 성능·호환성
11. 배포 형태

이미 답한 항목은 재질문하지 않는다.

## 37. 파생 요구사항 예시

-   **Character Template:** Character → Input → Camera → Interaction →
    UI → Spawn/Respawn → Save
-   **Environment Template:** Level → Asset → World 구조 → Editor
    Workflow → 성능 → Platform → Migration
-   **Interaction:** 대상 → 조건 → Input → 상태 → Prompt → 반복/취소 →
    Save
-   **Project Starter:** Plugin → Project Settings → 기본 Level → Asset
    구조 → 샘플 → 재사용
-   **Editor Tool:** 대상 Asset → Batch 수정 → Undo → 결과 → Runtime
    영향 → Migration

파생사항은 질문 후보이며 모두 강제하지 않는다.

## 38. Unreal 전용 Validation Checklist

### 구조

-   Editor/Runtime 경계
-   Level 의존성
-   Actor/System 관계
-   상태 수명
-   샘플/필수 기능 구분

### Input / Gameplay

-   입력 장치
-   Input Context
-   Interaction
-   Camera
-   UI 피드백

### Data

-   Runtime 상태
-   Save
-   Data 설정
-   교체 가능 요소

### 의존성

-   필수/외부 Asset
-   Plugin
-   Project Settings
-   특정 Level

### 재사용

-   Migration
-   샘플 제거 후 작동
-   프로젝트별 교체 지점
-   하드 의존성

### 환경

-   Unreal 버전
-   Target Platform
-   성능
-   Multiplayer
-   배포 형태

해당 항목만 검사한다.

## 39. 최종 기획서 추가 항목

필요한 경우 공통 최종 기획서에 다음을 추가한다.

-   Unreal Engine 버전
-   Template 사용 목적
-   Editor/Runtime 범위
-   Level/World 구조
-   핵심 Actor/System 관계
-   Input/Interaction
-   Runtime 상태와 Save
-   Asset/Plugin/Project Settings 의존성
-   사용자 교체 가능 요소
-   Migration/재사용 조건
-   Target Platform
-   Unreal 특화 성능 조건
-   배포 형태

필요 없는 빈 섹션은 만들지 않는다.

## 40. 공식 사실 기반 규칙

Unreal 플랫폼 사실을 근거 없이 추정하지 않는다.

기획에서 참고할 공식 핵심: - Unreal Engine은 Level/World 안에 Actor를
배치하고 Actor는 Component를 통해 기능을 구성할 수 있다. - Enhanced
Input 등 입력 시스템은 입력 동작과 Mapping Context 개념을 제공한다. -
SaveGame 시스템은 Runtime 상태 저장을 위한 공식 체계를 제공한다. - Asset
Migration은 Asset과 관련 의존성을 다른 프로젝트로 옮기는 공식 Workflow를
제공한다. - Editor 전용 기능과 Runtime 기능은 목적과 배포 결과가
다르므로 기획에서 경계를 명확히 하는 것이 중요하다.

구체 Blueprint/C++ 구현법은 기획서에 불필요하게 강제하지 않는다.

## 41. 최종 원칙

Unreal Template 기획의 핵심은
`어떤 Blueprint Node나 C++ Class를 쓸 것인가`가 아니다.

1.  Template은 누구의 어떤 반복 작업을 줄이는가?
2.  Editor와 Runtime 중 어디에서 기능이 존재하는가?
3.  Level·Actor·Asset·상태가 어떻게 관계하는가?
4.  사용자는 Input과 UI를 통해 어떻게 기능을 사용하고 확장하는가?
5.  무엇이 저장되고 얼마나 오래 유지되는가?
6.  어떤 Asset·Plugin·Project Settings가 필수인가?
7.  다른 프로젝트로 옮겨도 재사용 가능한가?
8.  Target Platform과 성능·버전 범위가 명확한가?

이 질문들이 해결되면 공통 Validation Rules로 검증하고 최종 개발 기획서로
통합한다.
