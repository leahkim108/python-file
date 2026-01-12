# 중첩 for문
""" for dan in range(2,5):
    print(dan, '단')
    for num in range(1,10):
        print(f'{dan} X {num} = {dan * num}') """



""" 
실패
a = int(input('몇층?: '))
for i in range(a+1):
    print('*'*i, end="")
    for j in range(i+1):
        print(" ", end="")

for i in range(a+1):
    print(" "*(a+1-i))
    for j in range(i+1):
        print("*", end="")

for i in range(a+1):
    print(' '*(a+1-i))
    for j in range(2*i+1):
        print("*", end="")
 """

"""
컴공분 답안
lay = int(input("층수를 입력하세요: "))
for i in range(lay+1):
    print("*"*(i) , end="")
    for j in range(i+1):
        print(" ", end="")
    print()
print()
for i in range(lay,0,-1):
    print(" "*(lay-i), end="")
    for j in range(i):
        print("*", end="")
    print()
print()
for i in range(lay):
    print(" "*(lay-1-i), end="")
    for j in range(2*i+1):
        print("*", end="")
    print()

 """

""" 
n = int(input("몇 층?: "))
for i in range(1, n+1):
    print("*"*i, end="")
    for j in range(i+1):
        print(" ", end="")
    print()
print()

for i in range(n+1, 0, -1):
    print(" "*(n-i+1), end="")
    for j in range(i-1):
        print("*", end="")
    print()
print()

for i in range(1, n+1):
    print(" "*(n-i+1), end="")
    for j in range(2*i - 1):
        print("*", end="")
    print()

 """



a = int(input())
for j in range(a+1):
    for i in range(j):
        print("*", end="")
    print()
print()
for j in range(a, 0, -1):
    print(' '*(a-j), end="")
    for i in range(j):
        print('*', end='')
    print()
print()
for j in range(1, a+1):
    print(' '*(a-j), end="")
    for i in range(2*j-1):
        print("*", end="")
    print()



