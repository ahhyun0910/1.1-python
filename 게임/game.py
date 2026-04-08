import random

내체력 = 100
몬스터체력 = 100

스킬 = "\n 1. 베기 \n 2. 강타 \n 3. 연속공격 \n 4. 회복"

print("내 체력: ", 내체력)
print("몬스터 체력: ", 몬스터체력)
print("사용 가능한 스킬: ", 스킬)
선택 = input("스킬 번호를 생각하시오: ")

a = int(input("첫 번째 공격: "))
b = int(input("두 번째 공격: "))

if 선택 == 1:
    데미지 = random.randint(10, 20)
    print("베기 사용!")

elif 선택 == 2:
    데미지 = random.randint(20,30)
    print("강타 사용!")

elif 선택 == 3:
    데미지1 = random.randint(5, 15)
    데미지2 = random.randint(5, 15)
    데미지 = 데미지1 + 데미지2
    print('연속공격!', 데미지1, '+', 데미지2)

elif 선택 == 4:
    회복량 = random.randint(10, 25)
    내체력 += 회복량
    print("회복!", 회복량, "회복했다!")

else:
    print("잘못된 입력")
    데미지 = 0

몬스터체력 -= 데미지

print("몬스터에게", 데미지, "피해!")
print("몬스터에게 남은 채력: ", 몬스터체력)

몬스터공격 = random.randint(10, 25)
내체력 -= 몬스터공격

print("몬스터의 공격!", 몬스터공격, "만큼 피해를 입었다.")
print("내 남은 체력: ", 내체력)