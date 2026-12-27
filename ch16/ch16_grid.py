"""V03 격자를 파이썬으로 다시 만든다. 가구 값은 화면의 예시와 같은 가상 값이다."""

EF, EXP = 1500, 380                       # 비상자금, 월 지출(만원)
MS = [0.5, 1, 3, 6, 12, 36, 120]          # 손해 크기 = 월 지출 몇 개월분
QS = [0.5, 0.2, 0.05, 0.01, 0.001]        # 한 해에 일어날 확률(눈금)


def money(x):
    """1억 원 이상은 억 원, 100만 원 미만은 소수 한 자리(만원)."""
    if x >= 10000:
        return f"{x / 10000:.2f}억"
    return f"{x:,.1f}" if x < 100 else f"{x:,.0f}"


def grid(share):
    line = EF * share / 100
    print(f"몫 {share}%: 선 {money(line)}만원 = 월 지출 {line / EXP:.1f}개월")
    above = 0
    for months in MS:
        size = months * EXP
        side = "아래" if size <= line else "위"
        above += side == "위"
        cells = "".join(f"{money(q * size):>7}" for q in QS)
        print(f"{months:>4}월 {money(size):>6} {side}|{cells}")
    print(f"  선 위 크기 {above} / {len(MS)}")
    return line


for share in (100, 50):
    grid(share)
    print()

small = 0.5 * EXP * 0.5
large = 120 * EXP * 0.001
print(f"연 50%의 {money(0.5 * EXP)}만원 손해: 기대 손해 {small:.1f}만원(선 아래)")
print(f"연 0.1%의 {money(120 * EXP)}원 손해: 기대 손해 {large:.1f}만원(선 위)")
