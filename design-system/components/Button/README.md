# Button

흐름을 앞으로 보내는 56px 꽉 찬 버튼이에요(Primary, Secondary × 기본·눌림·비활성).

- Figma: `Button / Fill` (370×56) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.Button`

## 언제 쓰나요

- Primary는 화면마다 하나, 흐름을 앞으로 보내는 행동에만 써요(혜택 확인하기, 완료).
- Secondary는 같은 화면의 다른 길이에요(다른 카드도 등록하기). Primary 위에 `spacing-8` 간격으로 쌓아요.
- 필수 입력이 다 차기 전까지는 disabled예요. 카드 등록은 카드 번호·금융사·신용/체크·카드 이름이 다 있어야 '완료'가 켜져요.
- 라벨은 2~8자 동사구, 마침표 없이.

## 스펙

- 높이 56, 패딩 `spacing-16`, `radius-12`, 라벨 `body-16-medium`
- Primary `action-primary-default` → 눌림 `action-primary-pressed`, 라벨 `action-primary-foreground`
- Secondary `action-secondary-default` → 눌림 `action-secondary-pressed`, 라벨 `action-secondary-foreground`
- Disabled `action-disabled-background` / `action-disabled-foreground`
- ⚠ 흰 라벨과 Blue/60 대비가 2.9:1이에요. 라벨을 16px Medium 아래로 줄이지 마세요.

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `variant` | `'primary' \| 'secondary'` |  |
| `state` | `'default' \| 'pressed' \| 'disabled'` | pressed는 시안용. 실제로는 :active |
| `disabled` | `boolean` | state='disabled'와 같아요 |
| `iconLeft / iconRight` | `IconName` | 선택 |
| `children` | `string` | 라벨 |
| `onClick` | `() => void` |  |

## 예시

```jsx
<Button variant="primary">혜택 확인하기</Button>
```
