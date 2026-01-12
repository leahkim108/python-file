# 튜플 ()
t1 = (10,20,30)   # 튜플
print(t1)

t2 = 10, 20, 30   # 튜플
print(type(t2))

t3 = (10,)
print(t1[0], t1[1], t1[2])

# t1[0] = 30        # Error 불변 자료형: 수정 불가

# 반복문
for x in t1:
    print(x)

# 슬라이싱
print(t1[1:])

# 튜플 메서드
# count()
print(t1.count(20))

# index()
print(t1.index(30))

t = (10, 20, 30)
a, b, c = t
print(a,b,c)

# 값 교환
x, y = 1, 2
x, y = y, x

print(x, y)
