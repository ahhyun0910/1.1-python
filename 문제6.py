courses = {     
    "김민준":["파이썬","자료구조"],
    "이서연":["파이썬","인공지능"],
    "박지후":["자료구조","인공지능"],
    "최하은":["파이썬","자료구조"]
}
target="김민준"    
n,m=[],[]   
find=courses.get(target)    
for i in courses.keys() :  
    if find[0] in courses.get(i) or find[1] in courses.get(i):
        n.append(i)
n.remove(target)
for i in courses.values() :
    if i[0] not in m:
        m.append(i[0])
    if i[1] not in m: 
        m.append(i[1])
m.remove(find[0]);m.remove(find[1])
print(n) 
print(m)