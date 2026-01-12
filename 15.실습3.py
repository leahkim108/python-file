# 조건문

""" id = input()
password = input()

if password == 'kyk1004':
    print('로그인이 완료되었습니다.')
else:
    print('아이디나 비밀번호가 틀렸습니다.') """


# 다중, 중첩 조건문
# 로그인을 하고, 
# 사용한 금액이 어느정도인가요?
# 등급, 혜택?

id = input('id를 입력하세요: ')
password = input('비밀번호를 입력하세요: ')

if password == 'kyk1004':
    print('로그인이 완료되었습니다.')

    사용금액 = int(input('사용금액을 입력하세요: '))
    if 사용금액 >= 100000000:
        print('Gold등급입니다.')
    elif 사용금액 >= 50000000:
        print('Silver등급입니다.')
    else:
        print('Red등급입니다.')

else:
    print('아이디나 비밀번호가 틀렸습니다.')
    

# 지갑에 얼마 있나요?

t = '오늘 점심은...'
money = int(input('카드에 돈이 얼마 있나요? '))

if money >= 20000:
    print(t, '치킨이다!')
elif money >= 10000:
    print(t + '떡볶이다!')
else:
    print(t, '굶는다!')



