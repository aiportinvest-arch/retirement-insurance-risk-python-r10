"""13장 (a): 일부보험 비례 보상을 파이썬으로 다시 쓴다. 금액은 만원, 가상 값."""


def payout(value, insured, loss, r=0.8):
    """value 재건축가, insured 가입금액, r 기준 비율. r=None 이면 비례 없음."""
    if value <= 0 or insured <= 0:
        return 0
    if r is None or insured >= r * value:
        return min(loss, insured)
    return min(insured, loss * insured / (r * value))


VALUE = 30000
print("재건축가", VALUE, "/ 기준 80% -> 기준선", 0.8 * VALUE)
print()
print("가입비율   손해1000  손해5000  손해15000  손해30000")
for share in (0.3, 0.5, 0.6, 0.8, 1.0):
    ins = VALUE * share
    row = [payout(VALUE, ins, loss) for loss in (1000, 5000, 15000, 30000)]
    print("%6.0f%%  " % (share * 100) + "".join("%10.0f" % x for x in row))

print()
print("가입 15000, 손해 5000 에서 기준만 바꾼다")
for label, r in (("80%", 0.8), ("100%", 1.0), ("비례 없음", None)):
    got = payout(VALUE, 15000, 5000, r)
    print("  %-7s 받는 돈 %7.0f  내 몫 %7.0f" % (label, got, 5000 - got))

print()
print("재건축가가 오르는데 가입금액(24000)을 그대로 두면")
for value in (30000, 33000, 36000, 40000):
    got = payout(value, 24000, 5000)
    print("  재건축가 %6d  가입비율 %4.0f%%  받는 돈 %6.0f" % (value, 24000 / value * 100, got))
