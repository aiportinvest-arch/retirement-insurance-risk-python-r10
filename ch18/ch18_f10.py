"""F10(차액 적립)을 합과 닫힌 식 두 가지로 다시 쓴다. 보험료·환급금은 가상 값이다."""

W, T = 25, 3                    # 종신·정기 월 보험료(만원)
DIFF = W - T


def f10_sum(diff, r, months):
    return sum(diff * (1 + r / 12) ** (months - k) for k in range(months))


def f10_closed(diff, r, months):
    i = r / 12
    if i == 0:
        return diff * months
    return diff * (1 + i) * ((1 + i) ** months - 1) / i


print("연 수익률 | 10년 | 20년 | 30년 (만원)")
for r in (-0.02, 0.0, 0.02, 0.04, 0.06):
    vals = []
    for years in (10, 20, 30):
        a, b = f10_sum(DIFF, r, 12 * years), f10_closed(DIFF, r, 12 * years)
        assert abs(a - b) < 1e-6
        vals.append(a)
    print(f"  {r:+.0%} | " + " | ".join(f"{v:>7,.0f}" for v in vals))

paid = W * 12 * 20
term = T * 12 * 20
print(f"20년 납입 {paid:,} = 정기 {term:,} + 적립 원금 {DIFF * 240:,}")

# 20년 환급금을 가정값으로 넣었을 때, 적립 잔액이 같아지는 연 수익률(이분법)
for surr in (4000, 5000, 6000, 8000):
    lo, hi = -0.10, 0.20
    for _ in range(100):
        mid = (lo + hi) / 2
        if f10_sum(DIFF, mid, 240) < surr:
            lo = mid
        else:
            hi = mid
    print(f"환급금 {surr:,}만원과 같아지는 수익률 {lo:+.2%}")

early = f10_sum(DIFF, 0.04, 240)
late = early / (1 + 0.04 / 12)
print(f"월초 {early:,.1f} / 월말 {late:,.1f} / 차 {early - late:,.1f}만원")
skip = f10_sum(DIFF, 0.04, 240) - f10_sum(DIFF, 0.04, 180)
print(f"마지막 5년 적립 {f10_sum(DIFF, 0.04, 60):,.0f}, 처음 5년 적립 {skip:,.0f}")
