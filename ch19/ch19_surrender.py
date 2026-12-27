"""V06의 표를 다시 만든다. 환급금은 화면의 예시와 같은 가상 값이다."""
from decimal import Decimal, ROUND_HALF_UP

M = 20                                              # 월 보험료(만원)
SV = {1: 0, 2: 150, 3: 430, 5: 950, 7: 1550, 10: 2450}


def pct(x):
    """화면처럼 소수 둘째 자리에서 반올림(5는 올림)."""
    return Decimal(str(x * 100)).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)


print("년 | 납입 | 환급금 | 환급률 | 덜 받음 | 구간 증가율")
prev_y, prev_sv = 0, 0
for y, sv in SV.items():
    paid = M * 12 * y
    step = (sv - prev_sv) / (M * 12 * (y - prev_y))
    print(f"{y:>2} | {paid:>5,} | {sv:>5,} | {pct(sv / paid):>5}% | {paid - sv:>4,} | {step:.0%}")
    prev_y, prev_sv = y, sv

first = next((y for y, sv in SV.items() if sv >= M * 12 * y), None)
print("환급률이 처음 100% 이상인 행:", first, "년")
print(f"2년 환급률: 파이썬 기본 서식 {150 / 480:.1%}, 화면 방식 {pct(150 / 480)}%")

print("해약하지 않고 3년에서 10년까지 더 냈을 때")
more_paid = M * 12 * 7
more_back = SV[10] - SV[3]
print(f"  더 낸 돈 {more_paid:,}, 늘어난 환급금 {more_back:,}, 차이 {more_back - more_paid:+,}")


def saving(rate, months):
    return sum(M * (1 + rate / 12) ** (months - k) for k in range(months))


print("같은 월 20만원을 10년 모으면(보장 없음, 가상 수익률)")
for r in (0.0, 0.02, 0.03):
    v = saving(r, 120)
    print(f"  연 {r:.0%}: {v:,.0f}만원, 10년 환급금과 차이 {v - SV[10]:+,.0f}")
