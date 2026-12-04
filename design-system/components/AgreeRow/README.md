# AgreeRow

약관 동의 화면의 '전체 동의' 행과 개별 약관 행이에요.

- Figma: `Form / Agree row` (354×40) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.AgreeRow`

## 언제 쓰나요

- 전체 동의를 켜면 개별 항목이 모두 켜지고, 개별을 하나라도 끄면 전체 동의가 꺼져요.
- 개별 행 끝 화살표는 약관 본문으로 가요. 태그는 [필수]/[선택].

## 스펙

- 전체: 패딩 `spacing-20`, `radius-16`, `surface-secondary-subtle`, 라벨 `body-l-17-bold`
- 개별: 높이 24, 태그 `caption-14-medium` `text-input`, 라벨 `caption-14-regular` `text-secondary`
- 체크 원 24px: 꺼짐 `control-unchecked`, 켜짐 `icon-selected`

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `type` | `'all' \| 'item'` |  |
| `checked` | `boolean` |  |
| `label` | `string` |  |
| `tag` | `string = '[필수]'` | item만 |

## 예시

```jsx
<AgreeRow type="all" checked={true} />
```
