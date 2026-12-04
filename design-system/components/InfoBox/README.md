# InfoBox

제목이 있는 정보 안내 박스예요(운영 시간 등).

- Figma: `Feedback / Info box` (323×122) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.InfoBox`

## 언제 쓰나요

- 고객센터처럼 참고 정보를 묶어 보여줄 때 써요.

## 스펙

- WarningBox와 같은 박스 + 제목 `body-15-bold` `text-primary`, 간격 `spacing-8`

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `title` | `string` |  |
| `children` | `string` |  |

## 예시

```jsx
<InfoBox title="운영 시간 안내">접수  24시간 가능
답변  평일 10:00 ~ 19:00 (주말·공휴일 제외)</InfoBox>
```
