# 반복문
""" for 변수 in 반복횟수:
    명령블록1
    명령블록2 """

for i in range(5):
    print(i)

# 문자 자체를 반복하는 for문
for i in range(5):
    print('안녕하세요.')

for i in range(5):
    print(f'{i+1}위입니다.')

for i in range(1,6):
    print(f'{i}위입니다.')


# 300400500
for i in range(300, 600, 100):
    print(i, end='')


for i in range(3,6):
    print(i*100, end="")

# 3의 배수를 100까지만 출력하는 코드
# step 3의 배수
for i in range(3, 100, 3):
    print(i)

# step 사용하지 않고, if를 사용한 3의 배수
for i in range(1, 100):
    if i % 3 == 0:
        print(i)


""" for문은 무조건 1개만
*
**
***
****
*****

*****
 ****
  ***
   **
    *


    *
   ***
  *****
 *******
********* """

a = int(input('몇층?: '))
for i in range(a+1):
    print('*'*i)

a = int(input('몇층?: '))
for i in range(a+1):
    print(" "*(a-i),'*'*i)

a = int(input('몇층?: '))
for i in range(1, a+1):
    print(" "*(a-i), '*'*(2*i-1))


