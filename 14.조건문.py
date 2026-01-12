# 조건문
""" if 60 <= 시험점수: #True
    명령블록1
    명령블록2
    명령블록3

if 60 <= 팔굽혀펴기 or 60 <= 턱걸이: #True/F
    명령블록1
    명령블록2
    명령블록3 """

score = 50
if score > 60:
    print('합격입니다!')

턱걸이 = 10
팔굽혀펴기 = 35

""" if 턱걸이 >= 15 or 팔굽혀펴기 >=30:
    print('체력 테스트에 합격하셨습니다!') """
    

if 턱걸이 >= 15:
    print('합격입니다.')
if 턱걸이 <=10:
    print('불합격입니다.')

# if else
if 턱걸이 >= 15:
    print('합격입니다.')
else: # 나머지
    print('불합격입니다.')


# if elif else
if 턱걸이 >= 15:
    print('A등급')
elif 턱걸이 >= 10:
    print('B등급')
elif 턱걸이 >= 5:
    print('C등급')
else: # 나머지
    print('불합격입니다.')



# 중첩 조건문
턱걸이 = 15
if 턱걸이 >= 15:
    print('1차 합격입니다.')
    if 턱걸이 <=10:
        print('2차 합격입니다.')
    else:
        print('2차 불합격입니다.')
else:
    print('1차 불합격입니다.')