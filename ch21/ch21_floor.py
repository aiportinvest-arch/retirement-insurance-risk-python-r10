"""C01의 '바닥 위 몫'을 다시 쓴다. 공적 급여 금액은 모두 가상 값이다."""

INCOME = 600                                   # 월 소득(만원)


def left_over(income, public):
    return max(0, income - public)


def show(title, pub, ceiling=0):
    print(title)
    for name, value in pub.items():
        rest = left_over(INCOME, value)
        share = min(1, value / INCOME)
        entered = f"{value}만원" if value > 0 else "입력 전"
        bar = "#" * round(share * 20) + "." * (20 - round(share * 20))
        print(f" {name} {entered:>6} {share:>4.0%} [{bar}] 위 {rest}만원")
    if ceiling > 0:
        print(f"  의료비 상한 {ceiling}만원/년 = 월 소득 {ceiling / INCOME:.1f}달 치")
    else:
        print("  의료비 상한: 입력 전")


show("처음 값", {"장해": 0, "유족": 0, "산재": 0})
show("가상 조회값", {"장해": 200, "유족": 150, "산재": 420}, 300)
show("급여가 소득보다 큰 경우", {"장해": 700, "유족": 150, "산재": 420})

print("장해 급여를 잘못 짐작했을 때(실제 80만원이라고 가정)")
for guess in (80, 150, 250):
    rest = left_over(INCOME, guess)
    print(f"  짐작 {guess:>3}: 위 몫 {rest}, 차이 {left_over(INCOME, 80) - rest}만원")
