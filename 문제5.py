                                
                                
log = [
    ("user1","login"),
    ("user2","login"),
    ("user1","view"),
    ("user1", "logout"),
    ("user2", "view"),
    ("user2", "logout"),
    ("user1", "login")
]
user1_count = 0
user2_count = 0

for i in range(7):
    user, action = log[i]
    if user == "user1":
        user1_count += 1
    elif user == "user2":
        user2_count += 1

a = {'user1':user1_count,'user2':user2_count}
print(a)

if user1_count > user2_count:
    b = 'user1'
    print(b)
    print([b])
else:
    c = 'user2'
    print(c)
    print([c])
                                                