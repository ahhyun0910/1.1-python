import random
import time

w = ['cat', 'dog', 'fox', 'monkey', 'mouse', 'panda', 'frog', 'snake', 'wolf']

input('[타자게임] 준비되면 엔터')

n = 0
start = time.time()

while n < 5:
    q = random.choice(w)
    print(q)
    ans = input()
    if ans == q:
        n += 1
        print('pass\n')

end = time.time()
re = end - start

print("pass")
print("----------------------------------")
print(f"총 5개 단어를 맞추는 데 걸린 시간: {re:.2f}초")