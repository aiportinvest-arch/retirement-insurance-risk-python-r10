"""F13(필요 인상)과 F9(갱신형 누계)를 파이썬으로 다시 쓴다. 보험료 줄은 화면 예시와 같은 가상 값이다(만원)."""


def f13(lr, target):
    return lr / target - 1 if target > 0 else None


def f9path(annual, cycle, g, years):
    return [annual * (1 + g) ** (y // cycle if cycle > 0 else 0) for y in range(years)]


# (월 보험료, 갱신 주기 년). 0 = 비갱신
ROWS = [(8, 0), (6, 0), (3, 5), (3.5, 5), (1.5, 5), (3, 0), (0.2, 3), (0.2, 3), (1, 3), (20, 0)]


def household(g, years=20):
    path = [0.0] * years
    for prem, cycle in ROWS:
        for y, x in enumerate(f9path(prem * 12, cycle, g, years)):
            path[y] += x
    return sum(path), path[-1]


print("필요 인상(손해율 100%)")
for t in (75, 80, 85, 90):
    print(f"  목표 {t}%: {f13(100, t):+.1%}")

flat_total, flat_last = household(0)
print()
print(f"갱신형 줄 {sum(c > 0 for _, c in ROWS)}개, 지금 연 보험료 {flat_last:.1f}만원")
for years in (10, 20, 30):
    for g in (0, 0.1, 0.2, 0.4):
        tot, last = household(g, years)
        more = tot - household(0, years)[0]
        print(f"  {years}년 {g:>3.0%}: 누계 {tot:>6,.0f} 끝 해 {last:>5,.0f} 더 냄 {more:>5,.0f}")

print()
print("월 3만원, 5년마다 +40%, 20년:", round(sum(f9path(36, 5, 0.4, 20)), 2))
print("같은 인상률 20%, 20년 동안 갱신 횟수:")
for cycle in (1, 3, 5, 10):
    last = f9path(1, cycle, 0.2, 20)[-1]
    print(f"  {cycle:>2}년 주기: {19 // cycle}번, 마지막 해 {last:.2f}배")
