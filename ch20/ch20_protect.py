"""F12(보호 밖 금액)를 다시 쓴다. 회사별 금액은 가상 값이다."""

LIMIT = 10000                                  # 만원(1억원)


def f12(protected, limit):
    return max(0, protected - limit)


def view(amounts, limit=LIMIT):
    if limit <= 0:
        return None                            # 한도를 모르면 계산하지 않는다
    outs = [f12(a, limit) for a in amounts]
    return outs, sum(outs), sum(o > 0 for o in outs), sum(a > 0 for a in amounts)


cases = {
    "예시 (1.3억, 4천만, 0)": [13000, 4000, 0],
    "한 회사에 1.7억": [17000, 0, 0],
    "두 회사에 8,500씩": [8500, 8500, 0],
    "세 회사에 5,667씩": [5667, 5667, 5666],
    "두 회사가 모두 초과": [13000, 12000, 0],
}
print("경우 | 회사별 보호 밖 | 합 | 넘는 회사/금액 있는 회사")
for name, amounts in cases.items():
    outs, total, over, used = view(amounts)
    print(f"  {name}: {outs} | {total:,} | {over}/{used}")

amounts = cases["예시 (1.3억, 4천만, 0)"]
print(f"잘못된 계산: 전체 합 {sum(amounts):,}에서 한도를 한 번 빼면 {f12(sum(amounts), LIMIT):,}")
print(f"회사별 계산: {view(amounts)[1]:,}")

print("한도 값을 바꿔 넣으면(예시 금액)")
for limit in (0, 5000, 10000, 13000):
    r = view(amounts, limit)
    print(f"  한도 {limit:>6,}: " + ("계산 안 함(자료 없음)" if r is None else f"보호 밖 {r[1]:,}"))

# 회사 1의 1.3억원 안에 보호 대상이 아닌 변액 주계약 4,000만원이 섞였다고 가정
mixed, variable = 13000, 4000
print(f"섞어 넣으면 보호 밖 {f12(mixed, LIMIT):,}")
print(f"나눠 보면 보호 대상 {mixed - variable:,}의 보호 밖 {f12(mixed - variable, LIMIT):,}"
      f" + 보호 대상 아닌 {variable:,}")
