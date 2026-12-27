"""15장 (a): 겹친 배상책임의 분담을 두 방식으로 다시 쓴다. 금액은 만원, 가상 값."""


def by_limit(loss, limits):
    """한도 비례: 받는 돈 합을 한도 크기대로 나눈다."""
    total = sum(limits)
    paid = min(loss, total)
    return [paid * x / total for x in limits]


def by_independent(loss, limits):
    """독립책임액: 혼자였다면 낼 금액의 크기대로 나눈다."""
    alone = [min(loss, x) for x in limits]
    paid = min(loss, sum(limits))
    return [paid * a / sum(alone) for a in alone]


def extra(loss, limits):
    """둘째 계약부터로 더 받는 돈."""
    return min(loss, sum(limits)) - min(loss, max(limits))


LIMITS = [10000, 5000]
print("한도", LIMITS)
print("%6s %16s %16s %6s" % ("손해", "한도비례", "독립책임액", "extra"))
for loss in (3000, 8000, 12000, 15000, 20000):
    a = by_limit(loss, LIMITS)
    b = by_independent(loss, LIMITS)
    print("%6d %7.0f/%7.0f  %7.0f/%7.0f %6d" % (loss, a[0], a[1], b[0], b[1], extra(loss, LIMITS)))
    assert abs(sum(a) - sum(b)) < 1e-6  # 방식이 달라도 합은 같다

print()
print("셋째 줄(한도 10000)을 더하면")
for loss in (8000, 15000, 25000):
    two = min(loss, sum(LIMITS))
    three = min(loss, sum(LIMITS) + 10000)
    print("  손해 %6d: 두 건 %6d, 세 건 %6d, 늘어난 몫 %6d" % (loss, two, three, three - two))
