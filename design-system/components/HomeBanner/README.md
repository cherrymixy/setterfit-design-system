# HomeBanner

홈 맨 위 배너예요(추천 · 혜택 확인 중 · 카드 등록 유도).

- Figma: `Home / Banner` (362×176) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.HomeBanner`

## 언제 쓰나요

- Register: 카드가 없을 때. Checking: 카드는 있는데 혜택을 정리하는 중. Recommend: 업종 추천(카페 12곳 등).
- 추천 문구의 숫자는 실제 매장 수예요. 모르면 숫자를 빼요.

## 스펙

- 362×176, `radius-24`, `brand-secondary` 위 흰 격자
- 제목 `heading-21-bold`, 설명 `caption-14-medium` `text-secondary`
- CTA 40px `radius-12` `action-primary-default`
- 오른쪽 업종 일러스트(Illust / Category) — 코드에서는 업종 아이콘으로 대신해요.

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `type` | `'recommend' \| 'checking' \| 'register'` |  |
| `title / description / cta` | `string?` | 문구 덮어쓰기 |
| `category` | `Category` | 일러스트 업종 |

## 예시

```jsx
<HomeBanner type="recommend" />
```
