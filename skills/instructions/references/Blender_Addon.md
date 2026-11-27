# Blender Add-on Planning Template

## 1. 목적

Blender Add-on/Extension 프로젝트의 전문 기획 지식·질문·검증 기준이다.
공통 Core Process를 대체하지 않고 Blender 특화 요소를 추가한다. Python
구현법이 아니라 **Artist Workflow, Context, Mode, Selection, Blender
Data, 원본 보존, Undo, 성능, 호환성**을 기획한다.

## 2. 적용 대상

Modeling, UV, Material, Texture, Baking, Object/Mesh 관리, Asset,
Import/Export, Viewport 도구, Geometry Nodes 보조, 외부 DCC·게임 엔진
연동, Blender Extension 등에 적용한다.

## 3. 기본 원칙

-   현재 Context와 Mode가 결과에 영향을 주는지 확인한다.
-   Active Object와 Selected Objects를 구분한다.
-   Scene/Object/Mesh/Material 등 변경 대상을 구분한다.
-   원본 직접 변경, 복제, 비파괴 결과를 구분한다.
-   파괴적 작업은 Undo·복구·원본 보존을 검토한다.
-   기존 Modifier, UV, Material, Shape Key 등 Artist 작업 상태를
    보존해야 하는지 확인한다.
-   대량 Object·고밀도 Mesh는 성능을 검토한다.
-   UI보다 실제 제작 Workflow를 먼저 정의한다.
-   지원 Blender 버전과 환경을 명확히 한다.

## 4. 기능 영역

필요한 영역만 활성화한다.

-   Object / Mesh / Curve / Sculpt
-   UV
-   Material / Shader / Texture / Image
-   Modifier / Geometry Nodes
-   Baking
-   Collection / Scene / Asset
-   Viewport / Selection / Transform
-   Import / Export / File / Path
-   Render / Animation
-   Operator
-   Panel / Menu / Pie Menu
-   Hotkey / Keymap
-   Preferences
-   외부 프로그램 연동

## 5. 프로젝트 정의

필요한 경우 확인한다.

-   현재 Blender 작업의 어떤 문제가 있는가?
-   기존 작업은 어떤 단계로 진행되는가?
-   어떤 반복 작업을 줄이는가?
-   결과를 Artist가 계속 직접 편집해야 하는가?
-   제작 Pipeline의 어느 단계에서 쓰는가?
-   개인 Workflow용인가, 일반 배포용인가?
-   기존 Blender 기능을 묶는가, 새로운 Workflow를 제공하는가?

## 6. 요구사항

필요에 따라 데이터 읽기·생성·수정·삭제, Selection/Mode 변경, Modifier,
Material/UV, Object 생성·복제·병합, Import/Export, Batch Processing,
외부 프로그램, UI, 설정, 자동 처리를 구분한다.

원본 Geometry나 작업 데이터를 직접 변경하면 데이터 안전 검증을
활성화한다.

## 7. 사용 흐름

대표 흐름에서 필요한 경우 다음을 확인한다.

-   어떤 Workspace/Editor에서 시작하는가?
-   어떤 Mode인가?
-   무엇을 선택해야 하는가?
-   Active Object가 중요한가?
-   어디서 실행하는가?
-   실행 전 설정은?
-   실행 중 입력이 필요한가?
-   어떤 Object/Data가 생성·변경되는가?
-   결과 Selection/Active 상태는?
-   다음 제작 작업으로 어떻게 이어지는가?

## 8. Context / Mode

Object/Edit/Sculpt/Pose 등 지원 Mode를 명확히 한다.

-   특정 Mode 전용인가?
-   다른 Mode에서 실행하면?
-   자동 Mode 전환이 필요한가?
-   작업 후 원래 Mode 복귀가 필요한가?
-   Editor/Area Context가 사용자 경험에 영향을 주는가?

구체 Context Override 구현은 Codex 영역이다.

## 9. Selection / Active Object

Selection 기반 도구는 Active Object, Selected Objects, Edit Mode 선택
요소를 구분한다.

확인: - 선택 없음 / 하나 / 다중 선택 - 서로 다른 Object Type 혼합 -
Active Object가 기준인지 - 선택 순서가 의미 있는지 - 작업 후 Selection을
유지할지

## 10. Blender Data 관계

필요한 Data-block을 구분한다: Scene, Collection, Object, Mesh, Curve,
Material, Image, Node Tree, Action 등.

특히 Object와 Object Data를 혼동하지 않는다. 여러 Object가 같은
Mesh/Material을 공유할 때 수정 전파 여부, Data 복제 필요성, 생성 Data의
삭제 정책을 확인한다.

## 11. 원본·복제·비파괴

필요에 따라 다음을 구분한다.

-   원본 직접 수정
-   Object 복제
-   Mesh Data 복제
-   Modifier 기반 비파괴 처리
-   별도 Collection/Scene 결과
-   Export용 임시 데이터

사용자 관점에서 **원본 유지 여부와 결과 편집 가능성**을 명확히 한다.

## 12. Modifier

새 Modifier 추가, 기존 Modifier 수정, Stack 순서, Apply 여부, 기존 Stack
보존, 중복 Modifier 처리, 다중 Object 적용, 비파괴 유지 여부를 필요한
경우 결정한다.

## 13. Mesh / Modeling

필요한 경우 Object/선택 요소 범위, Topology 변경, Normals, UV, Vertex
Group, Shape Key, Material Slot, Modifier 영향, Batch 처리를 확인한다.
Topology 변화가 다른 데이터에 영향을 주면 파생 요구사항으로 검토한다.

## 14. UV

UV Map 대상, 미존재 시 생성, 기존 UV 덮어쓰기/새 Map, 선택 상태, 다중
Object, Texel Density/Packing/Seam 목표, 외부 UV 도구 연동, 원본 UV 보존
정책을 필요한 경우 정의한다.

## 15. Material / Texture / Image

기존 Material 수정, 새 Material, Material Slot, 공유 Material 영향, Node
Tree, Texture/Image 생성·연결, 외부 이미지 파일, 경로, Missing File,
사용 결과에 중요한 Color Space 조건 등을 필요한 경우 정의한다.

## 16. Baking

필요하면
`Source/High → Target/Low → Cage/설정 → Bake → Output → 결과 연결`
흐름을 정의한다.

High/Low/Cage 지정, 다중 세트 구분, Map 종류, Output/Naming, 덮어쓰기,
실패, 외부 Baker, Material 자동 연결을 필요한 수준에서 기획한다. 대량
Bake는 진행률·취소·실패 복구를 검토한다.

## 17. Geometry Nodes

기존/신규 Node Group, Modifier 관계, 사용자 Parameter, 입력
Object/Collection, Procedural 유지, Apply/Realize 필요성, 기존 Group
수정, Asset 재사용을 필요한 경우 정의한다. 내부 Node 그래프 구현은
필수일 때만 상세화한다.

## 18. Scene / Collection

새 Scene/Collection, 기존 계층 변경, Object 이동·링크, Viewport/Render
상태, Naming, 기존 Outliner 구조 보존, 결과 정리·삭제 방식을 필요한 경우
확인한다.

## 19. Import / Export

Format, 대상, Selection 기준, Transform/Scale, Material/Texture, Naming,
Output Folder, 덮어쓰기, Batch, 부분 실패, 외부 프로그램 요구를 필요한
경우 정의한다. 다른 DCC/게임 엔진 연동이면 입력·출력 조건을 명확히 한다.

## 20. UI 진입점

3D View Sidebar, Properties, Menu, Context Menu, Pie Menu, Operator
Search, Hotkey, Preferences 등에서 Workflow에 자연스러운 위치를
선택한다. 모든 진입점을 제공하려 하지 않는다.

## 21. Operator

필요한 경우 실행 조건, 입력 대상, 사용자 조정 값, 결과, 실패 조건, 반복
실행, Undo 기대, 진행 상태, 취소를 정의한다. 구체 `bpy.ops`나 Class
구조는 Codex 영역이다.

## 22. Preferences / 설정

전역 설정, 프로젝트 설정, Preset, 외부 프로그램 경로, Naming, Output
Path, 자동화 옵션, Hotkey 등을 필요한 경우 정의한다. 매 작업마다 바꾸는
값과 한 번 설정하는 값을 구분한다.

## 23. Undo / Redo / 복구

Blender 공식 API는 변경 Operator를 Undo Stack에 포함하는 방식을
제공한다. 기획에서는 구현보다 사용자가 되돌릴 필요가 있는지 판단한다.

우선 검토 대상: - Geometry 변경 - Object 삭제 - 대량 이름 변경 -
Material/UV 변경 - Modifier Apply - Batch 작업 - Scene 계층 변경

외부 파일 작업처럼 Undo만으로 부족하면 별도 복구 정책을 검토한다.

## 24. .blend 지속성

생성 Object/Data가 저장되는지, Add-on 상태가 프로젝트와 함께 유지돼야
하는지, Add-on 없이도 결과를 사용할 수 있어야 하는지, 외부 경로 이동
영향, Library Link/Append 관계를 필요한 경우 확인한다.

## 25. Handler / 자동 실행

Scene 변화, File Load/Save, Frame 변화 등 자동 반응은 Trigger, 대상,
실행 시점, 반복 위험, 사용자 On/Off, Load 시 동작, 실패 영향을 정의한다.

Blender 공식 API에는 Application Handler와 persistent handler 개념이
있다. 구체 등록 구현은 Codex 영역이다.

## 26. Thread / Background 제약

Blender 공식 Python API는 장기 실행 Python Thread 사용에 제약이 있음을
안내한다. 따라서 `Thread를 쓰면 된다`를 기획에서 임의 확정하지 않는다.

대신 사용자 관점에서 UI Block 허용 여부, 진행률, 취소, 외부 프로세스
필요성, 동시 작업 필요성을 정의한다.

## 27. 성능

고밀도 Mesh, 대량 Object/Material/Image, 반복 Geometry, 실시간 Viewport,
Modal Tool, Scene Scan, Batch Import/Export, 대량 Bake, Geometry Nodes
대량 처리에서 성능 검토를 활성화한다.

`빠르게`보다 실제 Artist Workflow 조건으로 작성하며 근거 없는 수치를
확정하지 않는다.

## 28. Blender 버전 / 호환성

최소 버전, 지원 범위, LTS 기준 여부, 특정 기능 필요 버전, OS, 다른
Add-on, 외부 프로그램 버전을 필요한 경우 명시한다. 광범위 버전 지원이
범위를 크게 키우면 Scope 결정으로 돌린다.

## 29. Add-on / Extension 배포

개인용과 배포용을 구분한다. Blender는 Extensions 시스템을 제공하므로
배포용이면 지원 버전, 이름·설명, 사용자 설정, 외부 의존성, 네트워크,
파일 접근, 라이선스, 업데이트 기대, 초기 설정 등을 필요한 범위에서
기획한다.

Manifest 작성·패키징·업로드는 구현/배포 영역이다.

## 30. 다른 Add-on / 외부 도구

`독립 / 선택 연동 / 필수 의존 / Data·UI·Hotkey 충돌 가능`으로 구분한다.

RizomUV, Substance 3D Painter, Unreal Engine 등과 연동하면 입력·출력
데이터와 실패 시 상태를 기획한다. 모든 Add-on 호환성을 요구하지 않는다.

## 31. 전문 질문 우선순위

1.  사용자가 언급한 제작 영역
2.  핵심 Artist Workflow
3.  Mode / Selection / Active Object
4.  원본 Geometry/Data 변경
5.  Data 공유 관계
6.  Undo·복구
7.  File I/O·외부 연동
8.  성능
9.  Blender 버전
10. 배포 조건

이미 답한 것은 재질문하지 않는다.

## 32. 파생 요구사항 예시

-   **Mesh 자동 수정:** Selection → Mode → Topology → UV/Normal/Shape
    Key 영향 → Undo → Batch
-   **Batch Export:** 대상 → Naming → Transform → Output → 덮어쓰기 →
    부분 실패 → 재실행
-   **Baking:** High/Low/Cage → Map → Output → 덮어쓰기 → 진행률 → 실패
    → 결과 연결
-   **외부 DCC 연동:** 대상 → Export → 외부 실행 → 결과 Import → 경로 →
    실패 → 재시도
-   **Modifier 자동화:** 대상 → 기존 Stack → 추가 위치 → Apply 여부 →
    원본 보존 → Undo

파생사항은 질문 후보이며 모두 강제하지 않는다.

## 33. Blender 전용 Validation Checklist

### Context / Selection

-   지원 Mode
-   Active Object
-   Selection 없음/단일/다중
-   혼합 Object Type
-   작업 후 Mode/Selection

### Data

-   변경 Data-block
-   Object/Data 공유
-   원본/복제
-   생성 Data 소유
-   삭제 영향
-   .blend 지속성

### Geometry

-   Topology
-   Normal
-   UV
-   Shape Key
-   Vertex Group
-   Material Slot
-   Modifier Stack

### 안전

-   파괴적 변경
-   Undo
-   복구
-   Batch 실패
-   외부 파일 덮어쓰기

### UI

-   진입점
-   실행 조건
-   진행 상태
-   취소
-   결과 피드백

### 성능

-   고밀도 Mesh
-   대량 Object
-   실시간 Viewport
-   Modal
-   Scene Scan
-   Batch/Bake

### 환경

-   Blender 버전
-   OS
-   다른 Add-on
-   외부 프로그램
-   Extension 배포

프로젝트에 해당하는 항목만 검사한다.

## 34. 최종 기획서 추가 항목

필요한 경우 공통 최종 기획서에 다음을 추가한다.

-   Blender 제작 영역
-   지원 Blender 버전
-   지원 Mode
-   Selection/Active Object 규칙
-   Blender Data 관계
-   원본 보존 정책
-   Modifier/Geometry/UV/Material 정책
-   Import/Export
-   Undo·복구
-   .blend 지속성
-   외부 도구 연동
-   Blender 특화 성능 조건
-   Add-on/Extension 배포 범위

필요 없는 빈 섹션은 만들지 않는다.

## 35. 공식 사실 기반 규칙

Blender 플랫폼 사실을 근거 없이 추정하지 않는다.

기획에서 참고할 공식 핵심: - Blender Python API는 Context, Operators,
Data API를 구분한다. - Operator는 실행 조건과 Context 영향을 받으며 Undo
지원 개념이 존재한다. - Blender Data는 Object와 Mesh/Material 같은
Data-block 관계를 가진다. - Application Handler를 통해 특정 Blender 상태
변화에 반응할 수 있다. - Blender 공식 문서는 Python Thread 사용에 중요한
제약을 안내한다. - Blender Extensions 시스템은 Add-on 배포 형식을
제공한다.

구체 API 구현법은 최종 기획에 불필요하게 강제하지 않는다.

## 36. 최종 원칙

Blender Add-on 기획의 핵심은 `어떤 Python API를 쓸 것인가`가 아니다.

1.  Artist가 어떤 제작 작업을 개선하려는가?
2.  어떤 Mode·Selection·Context에서 사용하는가?
3.  어떤 Blender Data를 읽고 변경하는가?
4.  원본과 결과의 관계는 무엇인가?
5.  기존 Modifier·UV·Material·Topology 등에 어떤 영향을 주는가?
6.  실패하거나 되돌릴 때 작업 데이터는 안전한가?
7.  대형 Scene·Mesh에서도 Workflow가 성립하는가?
8.  Blender 버전과 현재 개발 범위가 명확한가?

이 질문들이 해결되면 공통 Validation Rules로 검증하고 최종 개발 기획서로
통합한다.
