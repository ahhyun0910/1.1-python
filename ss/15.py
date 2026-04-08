kind = input("당신의 승객 유형은?[임산부, 노약자, 일반(어린이 포함)]: ")

if not kind == "일반":
    print("이용 가능")

else:
    print("이용 불가능")