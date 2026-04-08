a = dict({'자바': 80, 'php': 90, 'html': 70})
a['파이썬'] = 100
print(a)
del a['php']
print(a)

a['자바'] = 100
print(a)
a.clear()
print(a)