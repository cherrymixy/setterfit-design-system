# CardThumbnail

등록한 카드의 플레이트 이미지예요(카드 종류 × 크기).

- Figma: `Card / Thumbnail` (40×64 · 41×26 · 72×46 · 236×148) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.CardThumbnail`

## 언제 쓰나요

- 크기: tall(40×64, 카드 관리), s(41×26, 검색 혜택 행), m(72×46, 홈 내 카드), l(236×148, 카드 상세), mini(12×8, 인라인).
- 실제 카드 이미지를 받기 전까지 플레이트 색 + 칩으로 그려요. `art-*` 색은 여기서만 써요.

## 스펙

- 플레이트 `art-15171b`(Z everyday) / `art-5b6474`(ALL point) / `art-1e6fe0`(Simple Plan) / `art-f2c14e`(프렌즈 체크카드)
- 칩 `art-ffe7a3`

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `card` | `'Z everyday' \| 'ALL point' \| 'Simple Plan' \| '프렌즈 체크카드' \| 'blue'` |  |
| `size` | `'tall' \| 's' \| 'm' \| 'l' \| 'mini'` |  |

## 예시

```jsx
<CardThumbnail card="Z everyday" size="m" />
```
