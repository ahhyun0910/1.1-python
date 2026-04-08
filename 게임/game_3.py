import random

player_hp = 100
monster_hp = 150

while player_hp > 0 and monster_hp > 0:
    print("\n플레이어 HP:", player_hp, "| 몬스터 HP:", monster_hp)
    print("기술 선택: 1.베기 2.찌르기 3.때리기 4.회복")

    choice = input("번호 입력: ")

    
    if choice == "1":
        damage = random.randint(0, 12)
        print("베기 공격!", damage, "데미지")
        monster_hp -= damage

    elif choice == "2":
        damage = random.randint(0, 15)
        print("찌르기 공격!", damage, "데미지")
        monster_hp -= damage

    elif choice == "3":
        damage = random.randint(0, 13)
        print("때리기 공격!", damage, "데미지")
        monster_hp -= damage

    elif choice == "4":
        heal = 25
        player_hp += heal
        print("회복! HP", heal, "회복")

else:
    print("잘못된 입력")

if monster_hp > 0:
    monster_damege = random.randint(5, 12)
    print("몬스터 공격! 피해: ", monster_damege)
    while monster_damege > 0 and player_hp > 0:
        player_hp -= 1
        monster_damege -= 1
        print("플레이어 HP:", player_hp)

if player_hp <= 0 and monster_hp <= 0:
    print("\n비겼다! 둘다 쓰러졋다")
elif player_hp <= 0:
    print("플레이어 패배")
else:
    print("\n몬스터 처치!")

    
if monster_hp > 0:
    print("몬스터 공격!")
    player_hp -= 7


if player_hp <= 0:
    print("\n플레이어 패배")
else:
    print("\n몬스터 처치")