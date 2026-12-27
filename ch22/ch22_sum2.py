# 두 나라 보험료 합과 위험 6개 상태 세기를 파이썬으로 다시 쓴 것(가상 입력).


def sum2(home, hm, om, fx):
    """hm: 이 나라 월 보험료(한국은 만원), om: 다른 나라 월 보험료, fx: 1 US$ 당 값"""
    if not fx > 0:
        return None
    if home == "ko":
        return hm + om * fx / 10000
    if home == "mx":
        return hm + om * fx
    return hm + om / fx


# 상태 -> (이 나라에서 일이 나면, 다른 나라에서 일이 나면)
WHERE = {"none": ("빈칸", "빈칸"), "h0": ("지급", "확인 전"), "h1": ("지급", "지급(확인)"),
         "o0": ("확인 전", "지급"), "o1": ("지급(확인)", "지급"), "b": ("지급", "지급")}


def count(states):
    unk = sum(s in ("h0", "o0") for s in states.values())
    return unk, sum(s == "none" for s in states.values()), sum(s == "b" for s in states.values())


hm, om = 46.4, 300  # 예시 가구 월 보험료(만원), 가상의 미국 쪽 월 US$300
print("환율 0:", sum2("ko", hm, om, 0))
for fx in (1300, 1400, 1500):
    t = sum2("ko", hm, om, fx)
    print(f"1 US$ = {fx}원: 월 {t:.1f}만원, 연 {t * 12:.1f}만원")
print("환율 100원 변화의 월 영향(만원):", round(om * 100 / 10000, 2))
print("멕시코 판(MX$5,000 + US$200, 18):", sum2("mx", 5000, 200, 18))
print("미국 판(US$300 + MX$2,000, 18):", round(sum2("en", 300, 2000, 18), 2))

base = {"med": "h0", "death": "h0", "dis": "h0", "auto": "none", "home": "h0", "liab": "h0"}
edit = {"med": "h1", "death": "b", "dis": "h0", "auto": "o0", "home": "h1", "liab": "h0"}
for name, st in (("처음 값", base), ("고친 뒤", edit)):
    unk, none, both = count(st)
    print(f"{name}: 확인 전 {unk}/6, 계약 없음 {none}/6, 두 나라 모두 {both}")
    print("  다른 나라 칸:", " ".join(f"{r}={WHERE[s][1]}" for r, s in st.items()))
