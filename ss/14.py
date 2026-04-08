kind = input("당신의 승객 유형은?[임산부, 노약자, 일반]: ")

if kind == "임산부" or kind == "노약자":
    print("이용 가능")

elif kind == "일반":
    print("이용 불가능")