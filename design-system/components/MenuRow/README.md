# MenuRow

마이페이지·고객센터의 아이콘 + 라벨 + 값 + 화살표 메뉴 행이에요.

- Figma: `List / Menu row` (402×56) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.MenuRow`

## 언제 쓰나요

- 오른쪽 값은 현재 설정값일 때만(닉네임, 버전). 화살표는 다음 화면이 있을 때만.

## 스펙

- 높이 56, 패딩 16 / 24, 간격 `spacing-12`
- 라벨 `body-16-regular`, 값 `caption-14-regular` `text-tertiary`

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `icon` | `IconName?` | user, bell, headphones, clipboard-bold, logout… |
| `label` | `string` |  |
| `value` | `string?` |  |
| `chevron` | `boolean = true` |  |

## 예시

```jsx
<MenuRow icon="user" label="닉네임 변경" value="튼튼한이빨" />
```
