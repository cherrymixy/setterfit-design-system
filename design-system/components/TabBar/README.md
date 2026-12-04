# TabBar

홈, 혜택 매장, 마이페이지 세 탭으로 된 하단 탭 바예요.

- Figma: `Navigation / Tab bar` (402×94) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.TabBar`

## 언제 쓰나요

- 로그인 후 메인 세 화면에만 보여요. 흐름(카드 등록 등) 안에서는 숨겨요.
- 아이콘은 Bold 세트, 활성 탭만 `icon-strong`과 `text-primary`.

## 스펙

- 패딩 12 / 12 / 36 / 12(하단 홈 인디케이터 영역 포함)
- 라벨 `micro-12-medium`, 비활성 `text-disabled`
- 배경 `surface-base-white`

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `active` | `'home' \| 'store' \| 'my'` |  |

## 예시

```jsx
<TabBar active="home" />
```
