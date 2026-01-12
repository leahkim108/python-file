# 가위바위보

# 사용자가 입력을 하면 입력한 값과 랜덤으로 나온 값과 비교해서 승/패를 만듭니다.
# 1. 게임시작
#   1. 3판 2선승제
#   2. 단일게임
# 심화 3. 묵찌빠
# 2. 게임종료


""" import random

while True:
    s = int(input('1) 게임시작 2) 게임종료: '))
    
    u = 0
    ai = 0
    if s == 1:
        s2 = int(input('''하나를 선택하세요:)
1) 3판 2선승제 2) 단판: '''))
        
        ################ 3판 2선승제 ###############
        if s2 == 1:
            while True:
                c = ['가위', '바위', '보']
                a = random.choice(c)
                user = input('가위 바위 보!: ')
                if user == a:
                    print('무승부')
                elif (user == '가위' and a == "보") or (user == '바위' and a == "가위") or (user == '보' and a == "바위"):
                    u += 1
                    print('이겼다')
               

                elif (user == '가위' and a == "바위") or (user == '바위' and a == "보") or (user == '보' and a == "가위"):
                    ai += 1
                    print('졌다')
                

                if u == 2 and ai < 2:
                    print('승리했습니다.')
                    break
                elif ai == 2 and u < 2:
                    print('패배했습니다.')
                    break

        ################ 단판 ###############
        elif s2 == 2:
            while True:
                c = ['가위', '바위', '보']
                a = random.choice(c)
                user = input('가위 바위 보!: ')
                if user == a:
                    print('무승부')
                elif (user == '가위' and a == "보") or (user == '바위' and a == "가위") or (user == '보' and a == "바위"):
                    u += 1
                    print('승리했습니다.')
                    break
                
                elif (user == '가위' and a == "바위") or (user == '바위' and a == "보") or (user == '보' and a == "가위"):
                    ai += 1
                    print('패배했습니다.')
                    break           


    elif s == 2:
        print('게임을 종료합니다.')
        break
     """


# 묵찌빠

import random

while True:
    c = ['가위', '바위', '보']
    a = random.choice(c)
    user = input('가위 바위 보!: ')
    print(f'나: {user} VS AI: {a}')
    if user == a:
        print('무승부')
        continue
        
    elif (user == '가위' and a == "보") or (user == '바위' and a == "가위") or (user == '보' and a == "바위"):
        b = random.choice(c)
        user2 = input('묵찌빠!: ')
        if user2 == b:
            print(f'나: {user2} VS AI: {b}')
            print('승리했습니다.')
            break
        else:
            print(f'나: {user2} VS AI: {b}')
            while user2 != b:
                b = random.choice(c)
                user2 = input('묵찌빠!: ')
                if (user2 == '가위' and b == "보") or (user2 == '바위' and b == "가위") or (user2 == '보' and b == "바위"):
                    print(f'나: {user2} VS AI: {b}')
                    if user2 == b:
                        print(f'나: {user2} VS AI: {b}')
                        print('승리했습니다.')
                        break
                    else:
                        continue
                    
                elif (user2 == '가위' and b == "바위") or (user2 == '바위' and b == "보") or (user2 == '보' and b == "가위"):
                    print(f'나: {user2} VS AI: {b}')
                    if user2 == b:
                        print('패배했습니다.')
                        break
                    else:
                        continue


    elif (user == '가위' and a == "바위") or (user == '바위' and a == "보") or (user == '보' and a == "가위"):
        b = random.choice(c)
        user2 = input('묵찌빠!: ')
        if user2 == b:
            print(f'나: {user2} VS AI: {b}')
            print('패배했습니다.')
            break
        else:
            print(f'나: {user2} VS AI: {b}')
            while user2 != b:
                b = random.choice(c)
                user2 = input('묵찌빠!: ')
                if (user2 == '가위' and b == "보") or (user2 == '바위' and b == "가위") or (user2 == '보' and b == "바위"):
                    print(f'나: {user2} VS AI: {b}')
                    if user2 == b:
                        print(f'나: {user2} VS AI: {b}')
                        print('승리했습니다.')
                        break  
                    else:
                        continue
                
                elif (user2 == '가위' and b == "바위") or (user2 == '바위' and b == "보") or (user2 == '보' and b == "가위"):
                    print(f'나: {user2} VS AI: {b}')
                    if user2 == b:
                        print('패배했습니다.')
                        break 
                    else:
                        continue
    

