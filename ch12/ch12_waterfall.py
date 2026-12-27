"""12장 (a): 교통사고의 두 폭포(가해·피해)를 파이썬으로 다시 쓴다. 금액은 만원, 가상 값."""


def at_fault(person, car, lim_bi, lim_pd, min_bi=0, min_pd=0):
    """내가 낸 사고. 의무 몫은 화면에 나눠 보일 뿐 내 몫을 바꾸지 않는다."""
    paid_bi = min(person, lim_bi)
    paid_pd = min(car, lim_pd)
    mand = min(paid_bi, min_bi) + min(paid_pd, min_pd)
    own = paid_bi + paid_pd - mand
    mine = max(0, person - lim_bi) + max(0, car - lim_pd)
    return {"사고": person + car, "의무": mand, "내보험": own, "내몫": mine}


def victim(body, mycar, public, other_insured, other_lim, own_lim):
    """상대가 낸 사고. 공적 -> 상대 보험 -> 내 보장 순서로 뺀다."""
    loss = body + mycar
    pub = min(body, public)
    rest = loss - pub
    other = min(rest, other_lim) if other_insured else 0
    own = min(rest - other, own_lim)
    return {"사고": loss, "공적": pub, "상대": other, "내보험": own, "내몫": rest - other - own}


print("가해: 상대 사람 40000, 차 4500, 한도 30000/20000, 대물 의무 2000")
print(" ", at_fault(40000, 4500, 30000, 20000, min_pd=2000))
print("의무 몫을 0으로 두어도 내 몫은 같다")
print(" ", at_fault(40000, 4500, 30000, 20000))

print()
print("피해: 내 몸 3000, 내 차 1500, 상대 한도 30000")
for insured in (True, False):
    for own in (0, 1000, 4500):
        r = victim(3000, 1500, 0, insured, 30000, own)
        print("  상대%s 내보장 %4d -> 내 몫 %4d" % ("보험" if insured else "무보험", own, r["내몫"]))

print()
print("공적 보장은 몸 손해를 넘지 못한다 (몸 3000, 차 1500)")
for public in (1000, 9000):
    r = victim(3000, 1500, public, False, 0, 0)
    print("  공적 입력 %5d -> 적용 %5d, 내 몫 %5d" % (public, r["공적"], r["내몫"]))
