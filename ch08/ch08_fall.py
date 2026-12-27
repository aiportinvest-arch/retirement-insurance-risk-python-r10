"""S01 입원 한 번의 폭포 계산을 파이썬으로 다시 쓴다. 사고 값은 화면의 예시와 같은 가상 값이다(만원)."""


def fall(inc=600, lp=50, lm=2, bill=1000, pub=600, pinc=0, mand=0, has=True, ded=0, cop=20, oop=0):
    lost = inc * lp / 100 * lm
    loss = bill + lost
    pub_bill, pub_inc = min(bill, pub), min(lost, pinc * lm)
    mand_paid = min(bill - pub_bill, mand)
    left = bill - pub_bill - mand_paid
    own = left
    if has:
        own = min(left, ded + max(0, left - ded) * cop / 100)
        if oop > 0:
            own = min(own, oop)
    ins = left - own
    mine = loss - pub_bill - pub_inc - mand_paid - ins
    return dict(loss=loss, pub=pub_bill + pub_inc, mand=mand_paid, ins=ins, mine=mine,
                own=own, lost_left=lost - pub_inc)


def show(label, exp=380, ef=1500, **kw):
    r = fall(**kw)
    print(f"{label}: 사고 {r['loss']:,.0f} - 공적 {r['pub']:,.0f} - 의무 {r['mand']:,.0f}"
          f" - 내 보험 {r['ins']:,.0f} = 내 몫 {r['mine']:,.0f}"
          f" ({r['mine'] / exp:.1f}개월, 비상자금 {ef / r['mine']:.0%})")
    return r


base = show("처음 값")
print(f"  진료비 쪽 {base['own']:,.0f}, 소득 손실 쪽 {base['lost_left']:,.0f}"
      f" ({base['lost_left'] / base['mine']:.1%}), 막은 몫 {(base['loss'] - base['mine']) / base['loss']:.0%}")
show("일 못함 6개월", lm=6)
show("의료비 줄 없음", has=False)
show("진료비 5,000, 최대 300", bill=5000, oop=300)
show("공제 30", ded=30)
show("소득 보전 월 100", pinc=100)
print()
print("일 못하는 개월 -> 내 몫")
for lm in (0, 1, 2, 3, 6, 12):
    print(f"  {lm:>2}개월: {fall(lm=lm)['mine']:,.0f}만원")
