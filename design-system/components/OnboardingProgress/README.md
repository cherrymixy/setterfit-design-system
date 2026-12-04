# OnboardingProgress

회원가입에서 카드 등록까지 4단계 진행 바와 단계 숫자예요.

- Figma: `Onboarding / Progress` (354×10) — [Setterfit Design System](https://www.figma.com/design/4hU3YmWKFZsqI8akLIyTVJ/Setterfit-Design-System)
- 코드: `SetterFitDS.OnboardingProgress`

## 언제 쓰나요

- 헤더 바로 아래, 화면 제목 위에 둬요.
- 단계 숫자는 지금 단계만 `text-brand-readable`, 전체 수는 `text-disabled`.

## 스펙

- 바 4개 높이 4 · `radius-2` · 간격 `spacing-4`
- 켜진 바 `action-primary-default`, 꺼진 바 `border-subtle`

## Props

| prop | 타입 | 설명 |
| --- | --- | --- |
| `step` | `1–4` | 현재 단계 |
| `total` | `number = 4` |  |

## 예시

```jsx
<OnboardingProgress step={1} />
```
