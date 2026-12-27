"""G05 간병 일당 계산을 다시 쓰고, 화면에 없는 지급 일수 한도를 더한다. 값은 가상(만원)이다."""


def money(x):
    return f"{x / 10000:.2f}억원" if x >= 10000 else f"{x:,.0f}만원"


def g05(ben, cost, days, exp=380, ef=1500, limit=0):
    """limit>0이면 그 날수까지만 일당이 나온다. 그 뒤는 하루 간병비 전액이 내 몫이다."""
    paid_days = min(days, limit) if limit else days
    mine = max(0, cost - ben) * paid_days + cost * (days - paid_days)
    ratio = ben / cost if cost > 0 else None
    months = mine / exp if exp > 0 else None
    cover = ef / mine if mine > 0 else None
    return ratio, mine, months, cover


print("하루 간병비 15만원, 720일")
for ben in (0, 5, 10, 15):
    r, mine, m, c = g05(ben, 15, 720)
    cs = "—" if c is None else f"{c:.0%}"
    print(f"  일당 {ben:>2}: 덮는 비율 {r:.0%} 내 몫 {money(mine)} ({m:.1f}개월치) 비상자금 {cs}")

print()
print("일당 10만원, 간병 일수만 바꾼다")
for days in (180, 720, 1470):
    print(f"  {days:>4}일: {money(g05(10, 15, days)[1])}")

print()
print("지급 일수 한도 180일(화면에 없는 계산)")
for days in (180, 720, 1470):
    a, b = g05(10, 15, days)[1], g05(10, 15, days, limit=180)[1]
    print(f"  {days:>4}일: 한도 없음 {money(a)} / 한도 {money(b)} ({b / a:.1f}배)")

print()
print("비상자금 1,500만원이 바닥나는 날(하루 내 몫 = 15 - 일당)")
for ben in (0, 5, 10):
    print(f"  일당 {ben:>2}: {1500 / (15 - ben):.0f}일")
