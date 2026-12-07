# 토큰

> `design-system/tokens.json`에서 자동 생성돼요. 직접 고치지 마세요.

컴포넌트에는 **시맨틱 토큰**만 써요.

## 시맨틱 색

| 토큰 | 값 | 참조 | 쓰임 |
| --- | --- | --- | --- |
| `brand-primary` | `#2499ff` | blue-60 | Setterfit 대표 블루. 로고, 브랜드 그래픽, 선택 표시. Figma: Brand/Primary → Blue/60. |
| `brand-secondary` | `#cfe7ff` | blue-30 | Setterfit 보조 블루. 홈 배너 배경. Figma: Brand/Secondary → Blue/30. |
| `action-primary-default` | `#2499ff` | blue-60 | Primary 버튼 기본 배경. 흰 라벨과의 대비가 2.9:1이라 16px 이상 Medium 라벨에만 써요. Figma: Action/Primary/Default → Blue/60. |
| `action-primary-pressed` | `#0055d4` | blue-80 | Primary 버튼 눌림 배경. Figma: Action/Primary/Pressed → Blue/80. |
| `action-primary-subtle` | `#eaf5ff` | blue-20 | 선택과 강조의 옅은 배경. Figma: Action/Primary/Subtle → Blue/20. |
| `action-primary-foreground` | `#ffffff` | white | Primary 버튼 위 라벨과 아이콘. Figma: Action/Primary/Foreground → White. |
| `action-secondary-default` | `#eaf5ff` | blue-20 | Secondary 버튼 기본 배경. Figma: Action/Secondary/Default → Blue/20. |
| `action-secondary-pressed` | `#cfe7ff` | blue-30 | Secondary 버튼 눌림 배경. Figma: Action/Secondary/Pressed → Blue/30. |
| `action-secondary-foreground` | `#2499ff` | blue-60 | Secondary 버튼 라벨과 아이콘. Figma: Action/Secondary/Foreground → Blue/60. |
| `action-disabled-background` | `#eef1f6` | gray-20 | 비활성 버튼 배경. Figma: Action/Disabled/Background → Gray/20. |
| `action-disabled-foreground` | `#7f8a9d` | gray-60 | 비활성 버튼 라벨. Figma: Action/Disabled/Foreground → Gray/60. |
| `background-base` | `#ffffff` | white | 기본 화면 배경. Figma: Background/Base → White. |
| `background-subtle` | `#f6f8fb` | gray-10 | 목록·보조 화면 배경(홈, 마이페이지). Figma: Background/Subtle → Gray/10. |
| `background-brand` | `#eaf5ff` | blue-20 | 안내 섹션의 옅은 브랜드 배경. Figma: Background/Brand → Blue/20. |
| `background-inverse` | `#131313` | gray-100 | 어두운 배경. 선택된 필터 칩, 사진 삭제 버튼. Figma: Background/Inverse → Gray/100. |
| `surface-base-white` | `#ffffff` | white | 카드, 바텀시트, 리스트 아이템 표면. Figma: Surface/Base/White → White. |
| `surface-primary-subtle` | `#eaf5ff` | blue-20 | 선택된 항목, 혜택 배지, 안내 박스. Figma: Surface/Primary/Subtle → Blue/20. |
| `surface-secondary-subtle` | `#f6f8fb` | gray-10 | 입력칸, 세그먼트 트랙, 상태 배지. Figma: Surface/Secondary/Subtle → Gray/10. |
| `surface-inverse` | `#1f2329` | gray-90 | 토스트, 툴팁. Figma: Surface/Inverse → Gray/90. |
| `text-primary` | `#131313` | gray-100 | 제목과 주요 본문. Figma: Text/Primary → Gray/100. |
| `text-secondary` | `#3a4250` | gray-80 | 본문과 보조 정보. Figma: Text/Secondary → Gray/80. |
| `text-tertiary` | `#647084` | gray-70 | 힌트, 메타 정보, 캡션. Figma: Text/Tertiary → Gray/70. |
| `text-disabled` | `#9aa4b5` | gray-50 | 플레이스홀더와 비활성 라벨. 흰 배경 대비 2.6:1이라 정보 전달용으로 쓰지 않아요. Figma: Text/Disabled → Gray/50. |
| `text-brand` | `#2499ff` | brand-primary | 큰 브랜드 텍스트(18px 이상 Bold). Figma: Text/Brand → Brand/Primary. |
| `text-brand-readable` | `#0055d4` | blue-80 | 흰·옅은 배경 위 작은 브랜드 텍스트(혜택 %, 선택된 옵션, 진행 단계). 대비 6.6:1. Figma: Text/Brand/Readable → Blue/80. |
| `text-inverse` | `#ffffff` | white | 어두운 배경과 Primary 버튼 위 텍스트. Figma: Text/Inverse → White. |
| `text-danger` | `#f04452` | red-50 | 오류 안내와 삭제 액션. Figma: Text/Danger → Red/50. |
| `text-input` | `#1f2329` | gray-90 | 입력값과 선택지 기본 텍스트. Figma: Text/Input → Gray/90. |
| `icon-primary` | `#1f2329` | gray-90 | 기본 아이콘. Figma: Icon/Primary → Gray/90. |
| `icon-strong` | `#131313` | gray-100 | 진한 기본 아이콘(헤더, 탭 활성). Figma: Icon/Strong → Gray/100. |
| `icon-secondary` | `#647084` | gray-70 | 보조 아이콘. Figma: Icon/Secondary → Gray/70. |
| `icon-disabled` | `#9aa4b5` | gray-50 | 비활성·플레이스홀더 아이콘. Figma: Icon/Disabled → Gray/50. |
| `icon-selected` | `#2499ff` | brand-primary | 선택 상태 아이콘, 체크. Figma: Icon/Selected → Brand/Primary. |
| `icon-inverse` | `#ffffff` | white | 어두운 배경 위 아이콘. Figma: Icon/Inverse → White. |
| `border-subtle` | `#eef1f6` | gray-20 | 구분선, 리스트 경계. Figma: Border/Subtle → Gray/20. |
| `border-default` | `#dce2eb` | gray-30 | 입력과 컨테이너 테두리. Figma: Border/Default → Gray/30. |
| `border-strong` | `#647084` | gray-70 | 강조가 필요한 경계. Figma: Border/Strong → Gray/70. |
| `border-focus` | `#2499ff` | blue-60 | 입력 포커스와 선택 표시(2px). Figma: Border/Focus → Blue/60. |
| `border-danger` | `#f04452` | red-50 | 오류 상태 테두리. Figma: Border/Danger → Red/50. |
| `control-unchecked` | `#e3eaf5` | extra-check-off | 체크박스·토글 꺼짐 배경, 사진 자리. Figma: Control/Unchecked → Extra/check-off. |
| `status-info` | `#2499ff` | blue-60 | 일반 안내. Figma: Status/Info → Blue/60. |
| `status-success` | `#12b886` | green-50 | 완료와 승인. Figma: Status/Success → Green/50. |
| `status-warning` | `#ff8a3d` | orange-50 | 주의 또는 확인 필요. Figma: Status/Warning → Orange/50. |
| `status-pending` | `#ffc83d` | yellow-50 | 처리 대기. Figma: Status/Pending → Yellow/50. |
| `status-danger` | `#f04452` | red-50 | 오류와 실패, 스와이프 삭제 배경. Figma: Status/Danger → Red/50. |
| `status-info-subtle` | `#f5faff` | blue-10 | 안내 박스 옅은 배경. Figma: Status/Info/Subtle → Blue/10. |
| `status-success-subtle` | `#eafbf5` | green-10 | 완료 안내 옅은 배경. Figma: Status/Success/Subtle → Green/10. |
| `status-warning-subtle` | `#fff6ed` | orange-10 | 주의 안내 옅은 배경. Figma: Status/Warning/Subtle → Orange/10. |
| `status-pending-subtle` | `#fffae9` | yellow-10 | 대기 안내 옅은 배경. Figma: Status/Pending/Subtle → Yellow/10. |
| `status-danger-subtle` | `#fff3f4` | red-10 | 오류 안내 옅은 배경. Figma: Status/Danger/Subtle → Red/10. |
| `graphic-brand` | `#2d81ff` | blue-70 | 스플래시 주요 색. Figma: Graphic/Brand → Blue/70. |
| `graphic-brand-subtle` | `#dceaff` | extra-splash-light | 스플래시 배경. Figma: Graphic/Brand/Subtle → Extra/splash/light. |
| `graphic-brand-deep` | `#00122d` | blue-100 | 스플래시 어두운 영역. Figma: Graphic/Brand/Deep → Blue/100. |
| `graphic-accent` | `#0099ff` | extra-splash-sky | 그래픽 보조 색. Figma: Graphic/Accent → Extra/splash/sky. |
| `graphic-illust-line` | `#b1d8ff` | extra-illust-line | 업종·배너 일러스트 라인. Figma: Graphic/Illust Line → Extra/illust-line. |
| `overlay-dim` | `#13131399` | — | 바텀시트·모달 뒤 딤(gray-100 60%). Figma: Overlay/Dim. |

## Atomic 색

| 토큰 | 값 |
| --- | --- |
| `white` | `#ffffff` |
| `black` | `#000000` |
| `gray-10` | `#f6f8fb` |
| `gray-20` | `#eef1f6` |
| `gray-30` | `#dce2eb` |
| `gray-40` | `#bbc3d0` |
| `gray-50` | `#9aa4b5` |
| `gray-60` | `#7f8a9d` |
| `gray-70` | `#647084` |
| `gray-80` | `#3a4250` |
| `gray-90` | `#1f2329` |
| `gray-100` | `#131313` |
| `blue-10` | `#f5faff` |
| `blue-20` | `#eaf5ff` |
| `blue-30` | `#cfe7ff` |
| `blue-40` | `#96cdff` |
| `blue-50` | `#5db3ff` |
| `blue-60` | `#2499ff` |
| `blue-70` | `#2d81ff` |
| `blue-80` | `#0055d4` |
| `blue-90` | `#0048b6` |
| `blue-100` | `#00122d` |
| `red-10` | `#fff3f4` |
| `red-20` | `#fbc7cc` |
| `red-30` | `#f89ca3` |
| `red-40` | `#f4707b` |
| `red-50` | `#f04452` |
| `red-60` | `#d23946` |
| `red-70` | `#b42e3b` |
| `red-80` | `#97242f` |
| `red-90` | `#791924` |
| `red-100` | `#5b0e18` |
| `orange-10` | `#fff6ed` |
| `orange-20` | `#ffdbc1` |
| `orange-30` | `#ffc095` |
| `orange-40` | `#ffa569` |
| `orange-50` | `#ff8a3d` |
| `orange-60` | `#dd7532` |
| `orange-70` | `#bb6027` |
| `orange-80` | `#9a4a1d` |
| `orange-90` | `#783512` |
| `orange-100` | `#562007` |
| `green-10` | `#eafbf5` |
| `green-20` | `#b4ead9` |
| `green-30` | `#7edabe` |
| `green-40` | `#48c9a2` |
| `green-50` | `#12b886` |
| `green-60` | `#109f74` |
| `green-70` | `#0d8662` |
| `green-80` | `#0b6c4f` |
| `green-90` | `#08533d` |
| `green-100` | `#063a2b` |
| `yellow-10` | `#fffae9` |
| `yellow-20` | `#ffeebe` |
| `yellow-30` | `#ffe193` |
| `yellow-40` | `#ffd568` |
| `yellow-50` | `#ffc83d` |
| `yellow-60` | `#ddaa32` |
| `yellow-70` | `#bb8d27` |
| `yellow-80` | `#986f1d` |
| `yellow-90` | `#765212` |
| `yellow-100` | `#543407` |
| `violet-10` | `#f3f2ff` |
| `violet-20` | `#ccd0ff` |
| `violet-30` | `#a5aeff` |
| `violet-40` | `#7e8cff` |
| `violet-50` | `#6d72f1` |
| `violet-60` | `#5c59e4` |
| `violet-70` | `#4b3fd6` |
| `violet-80` | `#3d32ac` |
| `violet-90` | `#2f2681` |
| `violet-100` | `#211957` |
| `extra-check-off` | `#e3eaf5` |
| `extra-splash-light` | `#dceaff` |
| `extra-splash-sky` | `#0099ff` |
| `extra-illust-line` | `#b1d8ff` |
| `extra-keypad-bg` | `#d1d4db` |
| `extra-gray-300` | `#d9d9d9` |
| `extra-gray-700` | `#444444` |
| `art-d6e4ff` | `#d6e4ff` |
| `art-e6efff` | `#e6efff` |
| `art-5b6474` | `#5b6474` |
| `art-262b33` | `#262b33` |
| `art-ffe7a3` | `#ffe7a3` |
| `art-f2c14e` | `#f2c14e` |
| `art-c9d6ea` | `#c9d6ea` |
| `art-8ea2c2` | `#8ea2c2` |
| `art-6cc4ff` | `#6cc4ff` |
| `art-0e6fe0` | `#0e6fe0` |
| `art-3b3f46` | `#3b3f46` |
| `art-15171b` | `#15171b` |
| `art-1e6fe0` | `#1e6fe0` |
| `art-e9edf3` | `#e9edf3` |
| `art-b7c2d3` | `#b7c2d3` |
| `art-f7c27a` | `#f7c27a` |
| `art-e58a2b` | `#e58a2b` |
| `art-9be3c4` | `#9be3c4` |
| `art-2fa67a` | `#2fa67a` |

## 타입 스타일

| 클래스 | 크기 / 행간 / 굵기 / 자간 | 쓰임 |
| --- | --- | --- |
| `.title-40-regular` | 40px / 1.2 / 400 / 0 | 화면 제목(온보딩·결과 화면). Figma: Title/40 Regular. |
| `.title-28-bold` | 28px / 38px / 700 / -0.02em | 화면 제목(온보딩·결과 화면). Figma: Title/28 Bold. |
| `.title-26-bold` | 26px / 36px / 700 / -0.02em | 화면 제목(온보딩·결과 화면). Figma: Title/26 Bold. |
| `.heading-25-regular` | 25px / 30px / 400 / 0 | 시트 제목, 카드 헤드라인, 섹션 제목. Figma: Heading/25 Regular. |
| `.heading-21-bold` | 21px / 30px / 700 / -0.02em | 시트 제목, 카드 헤드라인, 섹션 제목. Figma: Heading/21 Bold. |
| `.heading-21-medium` | 21px / 30px / 500 / -0.02em | 시트 제목, 카드 헤드라인, 섹션 제목. Figma: Heading/21 Medium. |
| `.heading-20-bold` | 20px / 28px / 700 / -0.02em | 시트 제목, 카드 헤드라인, 섹션 제목. Figma: Heading/20 Bold. |
| `.body-l-18-bold` | 18px / 26px / 700 / 0 | 흐름 본문, 입력값, 매장명. Figma: Body L/18 Bold. |
| `.body-l-18-medium` | 18px / 26px / 500 / -0.02em | 흐름 본문, 입력값, 매장명. Figma: Body L/18 Medium. |
| `.body-l-18-regular` | 18px / 26px / 400 / 0 | 흐름 본문, 입력값, 매장명. Figma: Body L/18 Regular. |
| `.body-l-17-bold` | 17px / 24px / 700 / -0.01em | 흐름 본문, 입력값, 매장명. Figma: Body L/17 Bold. |
| `.body-l-17-regular` | 17px / 24px / 400 / -0.01em | 흐름 본문, 입력값, 매장명. Figma: Body L/17 Regular. |
| `.body-16-bold` | 16px / 24px / 700 / -0.02em | 버튼 라벨, 리스트 본문. Figma: Body/16 Bold. |
| `.body-16-medium` | 16px / 24px / 500 / -0.01em | 버튼 라벨, 리스트 본문. Figma: Body/16 Medium. |
| `.body-16-regular` | 16px / 24px / 400 / -0.01em | 버튼 라벨, 리스트 본문. Figma: Body/16 Regular. |
| `.body-15-bold` | 15px / 22px / 700 / -0.02em | 버튼 라벨, 리스트 본문. Figma: Body/15 Bold. |
| `.body-15-medium` | 15px / 22px / 500 / -0.01em | 버튼 라벨, 리스트 본문. Figma: Body/15 Medium. |
| `.body-15-regular` | 15px / 22px / 400 / -0.01em | 버튼 라벨, 리스트 본문. Figma: Body/15 Regular. |
| `.caption-14-bold` | 14px / 20px / 700 / -0.01em | 보조 정보, 배지, 메타. Figma: Caption/14 Bold. |
| `.caption-14-medium` | 14px / 20px / 500 / -0.02em | 보조 정보, 배지, 메타. Figma: Caption/14 Medium. |
| `.caption-14-regular` | 14px / 20px / 400 / -0.01em | 보조 정보, 배지, 메타. Figma: Caption/14 Regular. |
| `.caption-13-bold` | 13px / 18px / 700 / -0.01em | 보조 정보, 배지, 메타. Figma: Caption/13 Bold. |
| `.caption-13-medium` | 13px / 18px / 500 / -0.01em | 보조 정보, 배지, 메타. Figma: Caption/13 Medium. |
| `.caption-13-regular` | 13px / 20px / 400 / -0.01em | 보조 정보, 배지, 메타. Figma: Caption/13 Regular. |
| `.micro-12-medium` | 12px / 1.2 / 500 / 0.08em | 탭 라벨, 작은 배지, 카드명 보조. Figma: Micro/12 Medium. |
| `.micro-11-bold` | 11px / 16px / 700 / -0.01em | 탭 라벨, 작은 배지, 카드명 보조. Figma: Micro/11 Bold. |
| `.micro-10-bold` | 10px / 12px / 700 / 0.12em | 탭 라벨, 작은 배지, 카드명 보조. Figma: Micro/10 Bold. |
| `.micro-10-regular` | 10px / 14px / 400 / 0 | 탭 라벨, 작은 배지, 카드명 보조. Figma: Micro/10 Regular. |
| `.en-title-40-regular` | 40px / 1.2 / 400 / 0 | 카드명·영문 숫자 전용. Figma: EN / Title/40 Regular. |
| `.en-title-28-bold` | 28px / 38px / 700 / -0.02em | 카드명·영문 숫자 전용. Figma: EN / Title/28 Bold. |
| `.en-body-l-17-bold` | 17px / 24px / 700 / -0.01em | 카드명·영문 숫자 전용. Figma: EN / Body L/17 Bold. |
| `.en-body-16-bold` | 16px / 24px / 700 / -0.02em | 카드명·영문 숫자 전용. Figma: EN / Body/16 Bold. |
| `.en-body-15-bold` | 15px / 22px / 700 / -0.02em | 카드명·영문 숫자 전용. Figma: EN / Body/15 Bold. |
| `.en-body-15-regular` | 15px / 22px / 400 / -0.01em | 카드명·영문 숫자 전용. Figma: EN / Body/15 Regular. |
| `.en-caption-14-medium` | 14px / 20px / 500 / -0.02em | 카드명·영문 숫자 전용. Figma: EN / Caption/14 Medium. |
| `.en-caption-13-bold` | 13px / 18px / 700 / -0.01em | 카드명·영문 숫자 전용. Figma: EN / Caption/13 Bold. |
| `.en-caption-13-medium` | 13px / 18px / 500 / -0.01em | 카드명·영문 숫자 전용. Figma: EN / Caption/13 Medium. |
| `.en-caption-13-regular` | 13px / 20px / 400 / -0.01em | 카드명·영문 숫자 전용. Figma: EN / Caption/13 Regular. |
| `.en-micro-12-medium` | 12px / 1.2 / 500 / 0.08em | 카드명·영문 숫자 전용. Figma: EN / Micro/12 Medium. |
| `.en-micro-10-regular` | 10px / 14px / 400 / 0 | 카드명·영문 숫자 전용. Figma: EN / Micro/10 Regular. |

## 간격

| 토큰 | 값 | 쓰임 |
| --- | --- | --- |
| `spacing-2` | `2px` | 아이콘-텍스트 최소 간격. |
| `spacing-4` | `4px` | 배지·카운터 내부, 세그먼트 트랙 패딩. |
| `spacing-6` | `6px` | 아이콘과 짧은 라벨, 헬퍼 텍스트. |
| `spacing-8` | `8px` | 인라인 요소 기본 간격, 버튼 세로 스택. |
| `spacing-10` | `10px` | 토스트 아이콘-문구, 버튼 행. |
| `spacing-12` | `12px` | 리스트 행 내부 간격, 카드 그리드. |
| `spacing-14` | `14px` | 체크 옵션 패딩, 약관 행 간격. |
| `spacing-16` | `16px` | 화면 좌우 기본 여백, 카드 패딩. |
| `spacing-18` | `18px` | 입력칸 왼쪽 패딩, 마이카드 행 간격. |
| `spacing-20` | `20px` | 헤더 오른쪽 여백, 아코디언 세로 패딩. |
| `spacing-22` | `22px` | 카드 관리 항목 패딩. |
| `spacing-24` | `24px` | 시트 좌우 여백, 메뉴 행 패딩, 섹션 간격. |
| `spacing-28` | `28px` | 섹션 사이 간격. |
| `spacing-32` | `32px` | 큰 섹션 간격. |
| `spacing-36` | `36px` | 탭바 하단 안전 영역. |
| `spacing-40` | `40px` | 화면 상단 여백. |
| `spacing-48` | `48px` | 큰 블록 간격. |
| `spacing-56` | `56px` | 컨트롤 높이 단위(버튼·입력·헤더). |
| `spacing-64` | `64px` | 일러스트 주변 여백. |
| `spacing-72` | `72px` | 사진 썸네일 크기. |

## 모서리

| 토큰 | 값 | 쓰임 |
| --- | --- | --- |
| `radius-2` | `2px` | 진행 바. |
| `radius-4` | `4px` | 작은 장식. |
| `radius-6` | `6px` | 문의 상태 배지, 작은 카드 썸네일. |
| `radius-8` | `8px` | 혜택 배지(With card/With count). |
| `radius-10` | `10px` | 세그먼트 옵션, 드롭다운 항목, 중복확인 버튼. |
| `radius-12` | `12px` | 버튼, 리스트 옵션, 안내 박스, 사진. |
| `radius-14` | `14px` | 입력칸, 셀렉트, 세그먼트 트랙, 선택 옵션. |
| `radius-16` | `16px` | 닉네임 필드, 매장 카드, 드롭다운, 약관 전체 동의. |
| `radius-20` | `20px` | 카드 관리 항목, 상태 토스트, 마이페이지 통계. |
| `radius-22` | `22px` | 카드 추가 버튼. |
| `radius-24` | `24px` | 홈 배너, 내 카드. |
| `radius-full` | `999px` | 토스트, 필터 칩, 상태 배지, 원형 아이콘 배경. |

## 그림자

| 토큰 | 값 | 쓰임 |
| --- | --- | --- |
| `shadow-xxs` | `0px 1px 0px 0px #0000004d` | 아주 얇은 하단 경계(Figma Shadow/XXS). |
| `shadow-xs` | `0px 2px 6px 0px #1a336614` | 떠 있는 작은 요소(Figma Shadow/XS). |
| `shadow-s` | `0px 8px 24px 0px #1a33661f` | 상태 토스트, 드롭다운(Figma Shadow/S). |
| `shadow-m` | `0px 10px 24px 0px #1a337329` | 카드 이미지(Figma Shadow/M). |
| `shadow-l` | `0px 12px 28px 0px #1a33661f` | 바텀시트(Figma Shadow/L). |
| `shadow-xl` | `0px 18px 36px -4px #1a33732e` | 큰 카드 이미지(Figma Shadow/XL). |
