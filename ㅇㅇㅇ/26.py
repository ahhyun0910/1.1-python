point = 0
sum = 0

while True:
    point = int(input("다트 점수를 입력하시오: "))
    print('이번 점수는', point)
    sum += point
    if sum >= 20:
        break

print('합계 점수는', sum)