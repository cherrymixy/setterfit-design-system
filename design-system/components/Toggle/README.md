# Toggle

알림 설정처럼 즉시 적용되는 켜기/끄기 스위치예요.

- Figma: `Form / Toggle` (52×32) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.Toggle`

## 언제 쓰나요

- 누르는 순간 저장돼요. 저장 버튼과 함께 쓰는 선택에는 체크(CheckOption)를 써요.

## 스펙

- 52×32, `radius-16`, 켜짐 `action-primary-default`, 꺼짐 `control-unchecked`, 손잡이 28px `surface-base-white`

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `on` | `boolean` |  |
| `onChange` | `() => void` |  |

## 예시

```jsx
<Toggle on={true} />
```
