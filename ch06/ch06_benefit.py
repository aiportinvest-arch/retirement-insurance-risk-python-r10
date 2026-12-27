"""G03 진단금 계산을 파이썬으로 다시 쓴다. 값은 화면의 예시 가구와 같은 가상 값(만원)이다."""


def money(x):
    return f"{x / 10000:.2f}억원" if x >= 10000 else f"{x:,.0f}만원"


def g03(lump, exp, treat=0, repl=0, months=12):
    """달마다 모자라는 돈, 기간 필요액, 덮는 비율, 버팀 개월, 남는 몫."""
    d = exp + treat - repl
    need = d * months if d > 0 else 0
    cov = min(1, lump / need) if need > 0 else None
    hold = lump / d if d > 0 else None
    return d, need, cov, hold, max(0, need - lump)


def line(label, **kw):
    d, need, cov, hold, short = g03(3000, 380, **kw)
    cs = "—" if cov is None else f"{cov:.0%}"
    hs = "—" if hold is None else f"{hold:.1f}개월"
    print(f"{label}: 월 {d:>3} 필요 {money(need)} 덮는 비율 {cs} 버팀 {hs} 남는 몫 {money(short)}")


print("진단금 3,000만원, 월 지출 380만원")
for t in (6, 8, 12, 24, 36, 60):
    line(f"치료 {t:>2}개월", months=t)

print()
print("치료비와 대체소득을 넣는다(치료 12개월)")
line("치료비 100, 대체소득 120", treat=100, repl=120)
line("대체소득 250", repl=250)
line("치료비 100, 대체소득 480", treat=100, repl=480)

print()
print("곡선이 100%에서 내려오기 시작하는 달")
first = next(t for t in range(1, 61) if g03(3000, 380, months=t)[2] < 1)
print(f"{first}개월째(버팀 개월 {3000 / 380:.2f})")

print()
print("12개월을 다 덮으려면")
print(f"진단금 {money(380 * 12)} (지금보다 {money(380 * 12 - 3000)} 많음)")
for t in (12, 24):
    print(f"치료 {t}개월, 진단금 3,000만원이 버티는 월 모자람: {3000 / t:.0f}만원 이하")
