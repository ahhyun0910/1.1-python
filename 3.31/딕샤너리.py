dict1 = {'하나': 1, '둘': 'two', '파이': 3.14}
dict2 = dict({'하나': 1, '둘': 'two', '파이': 3.14}) ##이게 기본
dict3 = dict([('하나', 1), ('둘', 'two'), ('파이', 3.14)])
dict4 = dict(하나=1, 둘='two', 파이=3.14)

print(dict1)
print(dict2)
print(dict3)
print(dict4)