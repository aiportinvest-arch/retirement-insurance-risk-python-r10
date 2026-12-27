"""V02의 손익분기 식을 다시 쓰고, 화면에 없는 '한 해 여러 번 청구'를 덧붙인다(가상 입력)."""
import math

A = {"ded": 20, "prem": 80}      # 만원
B = {"ded": 50, "prem": 74}


def f7(d_prem, d_ded):
    return d_prem / d_ded if d_ded > 0 else None


def cost(plan, q):
    """단순 기대 비용 = 연 보험료 + 청구 확률 x 자기부담금."""
    return plan["prem"] + q * plan["ded"]


d_ded = B["ded"] - A["ded"]
d_prem = A["prem"] - B["prem"]
p_star = f7(d_prem, d_ded)
print(f"더 지는 자기부담 {d_ded}만원, 아끼는 보험료 {d_prem}만원, p* = {p_star:.1%}")

print("청구 확률 |    A |    B | A - B")
for q in (0.0, 0.05, 0.10, 0.20, 0.30, 0.50, 1.0):
    print(f"   {q:>5.0%}  | {cost(A, q):>4.1f} | {cost(B, q):>4.1f} | {cost(A, q) - cost(B, q):+.1f}")

print("청구 횟수가 평균 m회인 포아송이면")
for m in (0.10, 0.20, 0.30):
    one = 1 - math.exp(-m)                       # 한 번이라도 청구할 확률
    two = 1 - math.exp(-m) * (1 + m)             # 두 번 이상
    gap = (A["prem"] + m * A["ded"]) - (B["prem"] + m * B["ded"])
    print(f"  m={m:.2f}: 1회 이상 {one:.1%}, 2회 이상 {two:.2%}, A - B = {gap:+.1f}만원")

print("B에서 한 해에 더 내는 돈(청구 횟수별)")
for n in (0, 1, 2, 3):
    extra = n * d_ded - d_prem
    print(f"  {n}회: {extra:+d}만원, 비상자금 1,500만원의 {max(extra, 0) / 1500:.1%}")

print("보험료 할인 폭에 따른 p*")
for prem_b in (80, 77, 74, 68, 50):
    ps = f7(A["prem"] - prem_b, d_ded)
    note = "할인 없음" if prem_b == A["prem"] else ("p* 100%" if ps >= 1 else "")
    print(f"  B 보험료 {prem_b}: p* = {ps:.1%} {note}")
