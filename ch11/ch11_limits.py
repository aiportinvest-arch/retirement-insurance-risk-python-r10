"""11장 (a): 대인·대물 한도를 따로 대는 계산을 파이썬으로 다시 쓴다. 금액은 만원, 모두 가상 값."""


def over(loss, limit):
    """한도를 넘는 몫. 한도 안이면 0."""
    return max(0, loss - limit)


def crash(bi, pd, lim_bi, lim_pd):
    """사고 한 건을 대인과 대물로 나눠 각각의 초과분을 낸다."""
    x_bi = over(bi, lim_bi)
    x_pd = over(pd, lim_pd)
    return x_bi, x_pd, x_bi + x_pd


def pooled(bi, pd, lim_bi, lim_pd):
    """버린 방식: 두 한도를 더해 '자동차 한도' 하나로 본다."""
    return over(bi + pd, lim_bi + lim_pd)


LIM_BI, LIM_PD, EXP = 30000, 20000, 380
CASES = [
    ("예시 사고", 20000, 4500),
    ("사람이 크게 다침", 40000, 4500),
    ("비싼 차", 20000, 25000),
    ("둘 다 큼", 40000, 30000),
]

print("한도: 대인 %d, 대물 %d, 월 지출 %d" % (LIM_BI, LIM_PD, EXP))
print("사고: 대인초과 + 대물초과 = 합 (한도합산 방식) 개월")
for name, bi, pd in CASES:
    x_bi, x_pd, tot = crash(bi, pd, LIM_BI, LIM_PD)
    bad = pooled(bi, pd, LIM_BI, LIM_PD)
    print("%s: %d + %d = %d (%d) %.1f" % (name, x_bi, x_pd, tot, bad, tot / EXP))

# 확인: 합산 방식은 언제나 따로 계산한 값 이하다
ok = all(
    pooled(b, p, LIM_BI, LIM_PD) <= crash(b, p, LIM_BI, LIM_PD)[2]
    for b in range(0, 60001, 2500)
    for p in range(0, 40001, 2500)
)
print("합산 <= 따로 (격자 전체):", ok)
