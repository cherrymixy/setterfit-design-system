# GuideBanner

스와이프·순서 변경 같은 제스처를 알려주는 흰 안내 배너예요.

- Figma: `Feedback / Guide banner` (323×44) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.GuideBanner`

## 언제 쓰나요

- 제스처가 처음 필요한 화면에서 한 번만 보여요.

## 스펙

- 패딩 12 / 16 / 12 / 14, `radius-12`, `surface-base-white`, 문구 `caption-14-medium` `text-secondary`

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `children` | `string` |  |

## 예시

```jsx
<GuideBanner>카드를 1초간 길게 누른 뒤 위아래로 옮겨보세요</GuideBanner>
```
