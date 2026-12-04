# SetterFit

SetterFit(세터핏)은 가진 카드를 등록하면 전월 실적, 할인 한도, 적용 가맹점까지 얽힌 카드 혜택을 한눈에 정리해 주는 카드 혜택 안내 앱이에요. 브랜드 문장은 **놓치는 혜택 없이, 나답게**.

이 시스템은 Figma 파일 [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)에서 동기화했어요. 값은 Figma 변수·스타일과 같고, 사용 규칙과 컴포넌트 문서는 Figma 설명과 앱 화면 기획을 바탕으로 정리했어요.

## 이 시스템으로 화면을 만들 때 (사람·Claude 공통)

1. 색은 **시맨틱 토큰만** 써요(`text-primary`, `surface-secondary-subtle`, `action-primary-default`…). `blue-60` 같은 Atomic 토큰과 hex 값은 컴포넌트에 직접 쓰지 않아요.
2. 글자는 타입 스타일 클래스로 써요(`body-16-medium`, `heading-21-bold`). 크기·굵기를 따로 정하지 않아요.
3. 간격과 모서리는 `spacing-*`, `radius-*` 토큰 값만 써요.
4. 화면 기본 단위: 폭 402(iPhone 16 Pro), 좌우 여백 `spacing-16`(시트는 `spacing-24`), 컨트롤 높이 56.
5. 이미 있는 컴포넌트가 있으면 새로 그리지 말고 `SetterFitDS.<Comp>`를 써요. 각 컴포넌트 문서는 `components/<Comp>/README.md`.
6. 없는 컴포넌트가 필요하면 기존 컴포넌트를 조합하고, 새로 만든 부분은 시안에 "신규"라고 표시해서 디자이너가 Figma에 추가할지 정하게 해요.

## 콘텐츠 원칙

- 해요체로 짧고 쉽게 써요: "카드 정보를 찾지 못했어요. 아래 정보를 직접 입력해 주세요", "평균 1일, 최대 3일 걸릴 수 있어요".
- 다음에 무슨 일이 생기는지, 숫자가 있으면 숫자로 말해요(기간, 자릿수, 시간대): "밤 9시부터 아침 8시까지는 보내지 않아요".
- 서비스가 확인하지 않은 혜택은 보여주지 않아요. 모르는 값은 "확인 중", 없는 값은 "없음"으로 쓰고 빈칸으로 두지 않아요.
- 카드 상세에서는 조건이 혜택보다 먼저 나와요: 전월 실적, 할인 한도, 연회비.
- 혜택 문구는 숫자 + 형태: "10% 할인", "500원 할인", "외 1장".
- 업종 이름은 표준 11종만 써요: 카페, 편의점, 마트, 외식, 배달, 베이커리, 주유, 쇼핑, 뷰티, 영화/문화, 교통.
- 브랜드명은 한글 문장에서 "세터핏", 영문에서 "SetterFit".

## 시각 기초

- **색 구조.** Atomic(Gray·Blue·Red·Orange·Green·Yellow·Violet 10~100) → Semantic(Action, Background, Surface, Text, Icon, Border, Control, Status, Graphic, Brand). 컴포넌트는 Semantic만 참조해요.
- **블루 하나.** `brand-primary`(Blue/60 #2499FF)가 유일한 강조색이에요: Primary 버튼, 포커스, 선택, 성공 체크. 흰·옅은 배경 위 작은 파란 글자는 대비를 위해 `text-brand-readable`(Blue/80)을 써요.
- **면.** 흐름 화면은 `background-base`(흰색), 홈·마이페이지 같은 목록 화면은 `background-subtle` 위에 흰 카드(`surface-base-white`)를 올려요. 입력칸, 트랙, 상태 배지는 `surface-secondary-subtle`, 선택된 것은 `surface-primary-subtle`.
- **빨강은 오류만.** `status-danger` / `text-danger` / `border-danger`는 오류, 실패, 삭제에만 써요.
- **글자.** Pretendard 하나. 화면 제목 `title-26-bold`/`title-28-bold`, 시트·카드 제목 `heading-20-bold`/`heading-21-bold`, 흐름 본문과 입력값 `body-l-17-*`, 버튼 `body-16-medium`, 보조 정보 `caption-13-*`/`caption-14-*`. 카드명처럼 영문·숫자가 주인 곳은 `en-*`(Google Sans Flex). 대부분 자간 −1~−2%.
- **모양.** 컨트롤 높이 56. 입력칸 `radius-14`, 버튼·리스트 행 `radius-12`, 매장 카드 `radius-16`, 카드 관리 항목 `radius-20`, 홈 카드·배너 `radius-24`, 토스트·칩·배지 `radius-full`.
- **깊이.** 대부분 평평해요. 그림자는 상태 토스트·드롭다운(`shadow-s`), 바텀시트(`shadow-l`), 카드 이미지(`shadow-m`, `shadow-xl`)에만.
- **움직임.** 선택 시트는 아래에서 올라오고, 하나를 고르면 확인 단계 없이 바로 닫혀요. 토스트는 2초 뒤 사라져요.

## 아이콘과 일러스트

- UI 아이콘은 Solar 세트(24px, 선 1.5px round)예요. 기본은 Linear, 탭 바와 강조는 Bold. 색은 `icon-primary`, 비활성 `icon-disabled`, 선택 `icon-selected`. 코드에서는 `SetterFitDS.Icon`(이름 목록은 `components/Icon/README.md`).
- 업종 아이콘은 11종, 1.8px 선 글리프를 `surface-primary-subtle` 원 안에 넣어요(`SetterFitDS.CategoryIcon`).
- 업종·빈 화면·웰컴 일러스트는 `graphic-illust-line` 선을 쓰는 라인 일러스트예요(Figma `Illust / *`).

## 접근성 메모

- 흰 글자와 `action-primary-default`(Blue/60)의 대비는 2.9:1이에요. Figma 원본 그대로 두었고, 그래서 Primary 버튼 라벨은 16px Medium 아래로 줄이지 않아요. 출시 전에 Blue/70 이상으로 올릴지 정해야 해요.
- `text-disabled`(Gray/50)는 흰 배경 대비 2.6:1이라 플레이스홀더·비활성에만 써요.

## 에셋

- `assets/Logos/` 워드마크·마크, `assets/Illustrations/` 업종·빈 화면·웰컴·문자 인증 일러스트, `assets/Card company logos/` 카드사 13곳, `assets/Mockups/`, `assets/System UI/`. 각 폴더 README에 쓰임이 있어요.
- 코드에서는 `SetterFitDS.Logo`, `SetterFitDS.Illustration`, `SetterFitDS.CardCompanyLogo`, `SetterFitDS.EmptyState`로 써요.

## 참고

- 카드 플레이트(CardThumbnail)는 실제 카드 이미지가 아니라 플레이트 색 + 칩으로 그려요. 실제 카드 이미지는 카드사 제공 이미지로 대체돼요.
- 텍스트·문구가 많은 일러스트(웰컴, 문자 인증)와 키보드·목업은 PNG, 나머지는 SVG예요.
- Google Sans Flex 폰트 파일은 포함하지 않았어요(대체 글꼴로 보여요). Pretendard Regular·Medium·Bold는 포함했어요.
- 이 시스템의 원본 저장소: [cherrymixy/setterfit-design-system](https://github.com/cherrymixy/setterfit-design-system). 바꿀 때는 Figma → 저장소 → 여기 순서예요(`workflow.md`).
