"""14장 (a): 홍수·지진 폭포를 파이썬으로 다시 쓴다. 금액은 만원, 가상 값."""


def flood(building, contents, aid, deductible, limit, covered=True):
    """손해 -> 공적 지원 -> 자기부담금 -> 내 자연재해 줄(한도까지) -> 내 몫."""
    loss = building + contents
    pub = min(loss, aid)
    left = loss - pub
    net = max(0, left - deductible)
    live = covered and limit > 0
    paid = min(net, limit) if live else 0
    return {
        "loss": loss, "aid": pub, "paid": paid, "mine": left - paid,
        "over": max(0, net - limit) if live else 0,
    }


def split_mine(r, deductible):
    """내 몫을 자기부담금 / 한도 초과 / 보장 밖 세 갈래로 나눈다."""
    if r["paid"] == 0 and r["over"] == 0:
        return (0, 0, r["mine"])
    ded = min(deductible, r["loss"] - r["aid"])
    return (ded, r["over"], r["mine"] - ded - r["over"])


print("건물 5000 + 가재 1000, 지원 200")
print("계약: 보험 / 내 몫 = 자기부담 + 초과 + 보장밖 (개월)")
CASES = [
    ("줄 없음", 0, 0, True),
    ("한도3000", 0, 3000, True),
    ("한도3000 부담100", 100, 3000, True),
    ("한도8000 부담100", 100, 8000, True),
    ("이번 사고 제외", 100, 3000, False),
]
for name, ded, lim, cov in CASES:
    r = flood(5000, 1000, 200, ded, lim, cov)
    d, o, u = split_mine(r, ded)
    print("%s: %d / %d = %d + %d + %d (%.1f)" % (name, r["paid"], r["mine"], d, o, u, r["mine"] / 380))

print()
print("공적 지원만 바꾼다 (줄 없음)")
for aid in (0, 200, 1000, 7000):
    r = flood(5000, 1000, aid, 0, 0)
    print("  지원 %5d -> 적용 %5d, 내 몫 %5d" % (aid, r["aid"], r["mine"]))
