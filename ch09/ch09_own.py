"""G04 한국 판의 내 몫 계산을 파이썬으로 다시 쓴다. 진료비는 화면의 예시와 같은 가상 값(만원)이다."""


def f3(amount, rate, cap=None):
    x = amount * rate
    return x if cap is None else min(x, cap)


def g04(B=1000, c=20, U=500, cap=0, rb=None, rn=None, ucap=0):
    """rb, rn은 실손 자기부담률(%). None이면 실손이 없는 것처럼 센다."""
    own = B * c / 100
    refund = max(0, own - cap) if cap > 0 else 0
    after = own - refund
    mine_b = after if rb is None else f3(after, rb / 100)
    mine_u = U if rn is None else f3(U, rn / 100, ucap if ucap > 0 else None)
    return dict(total=B + U, nhis=B - own, refund=refund,
                indem=(after - mine_b) + (U - mine_u), mine=mine_b + mine_u)


def show(label, exp=380, **kw):
    r = g04(**kw)
    print(f"{label}: 합 {r['total']:,.0f} = 건보 {r['nhis']:,.0f} + 상한 {r['refund']:,.0f}"
          f" + 실손 {r['indem']:,.0f} + 내 몫 {r['mine']:,.0f}"
          f" ({r['mine'] / r['total']:.0%}, {r['mine'] / exp:.1f}개월)")


show("처음 값")
show("실손 20/30", rb=20, rn=30)
show("실손 20/50", rb=20, rn=50)
show("상한 90", cap=90)
show("상한 90 + 실손 20/30", cap=90, rb=20, rn=30)
show("비급여만 고름(30)", rn=30)
show("비급여 5,000, 30%", U=5000, rb=20, rn=30)
show("비급여 5,000, 30%, 상한 500", U=5000, rb=20, rn=30, ucap=500)
