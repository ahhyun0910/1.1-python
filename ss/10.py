card = int(input("카드 잔액을 입력하시오: "))

if card >= 1000:
    print("버스탑승가능")

elif card < 1000:
    print("탑승불가능")