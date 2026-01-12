import random


rank = []
while True:
    menu = int(input('1) 게임 시작 2) 랭킹 보기 3) 도움말 4) 관리자 모드 5) 게임 종료 :'))
    if menu == 1:
        while True:
            cnt = 0
            level = int(input('난이도를 선택하세요 1)쉬움[1-50]] 2)보통[1-100] 3)어려움[1-500] :'))
            if level == 1:
                num = random.randint(1, 50)
                while True:
                    n = int(input('숫자를 입력하세요: '))
                    cnt += 1
                    if num < n:
                        print('DOWN')
                    elif num > n:
                        print('UP')
                    else:
                        print(f'정답입니다! 숫자는 {num}이었고, 시도횟수는 {cnt}번이었습니다.')
                        name = input('이름을 입력해주세요: ')
                        rank.append([cnt, name, level])
                        break
            elif level == 2:
                num = random.randint(1, 100)
                while True:
                    n = int(input('숫자를 입력하세요: '))
                    cnt += 1
                    if num < n:
                        print('DOWN')
                    elif num > n:
                        print('UP')
                    else:
                        print(f'정답입니다! 숫자는 {num}이었고, 시도횟수는 {cnt}번이었습니다.')
                        name = input('이름을 입력해주세요: ')
                        rank.append([cnt, name, level])
                        break
            elif level == 3:
                num = random.randint(1, 500)
                while True:
                    n = int(input('숫자를 입력하세요: '))
                    cnt += 1
                    if num < n:
                        print('DOWN')
                    elif num > n:
                        print('UP')
                    else:
                        print(f'정답입니다! 숫자는 {num}이었고, 시도횟수는 {cnt}번이었습니다.')
                        name = input('이름을 입력해주세요: ')
                        rank.append([cnt, name, level])
                        break

            re = input('다시 도전하시겠습니까?(Y/N) :')
            if re == 'Y':
                continue
            elif re == 'N':
                break
        print(rank)
        
    elif menu == 2:
        rank.sort()
        for r in range(len(rank)):
            if r < 5:
                if rank[r][2] == 1:
                    print(f'{r+1}위 {rank[r][1]} {rank[r][0]}회 난이도:[쉬움]')
                elif rank[r][2] == 2:
                    print(f'{r+1}위 {rank[r][1]} {rank[r][0]}회 난이도:[보통]')
                elif rank[r][2] == 3:
                    print(f'{r+1}위 {rank[r][1]} {rank[r][0]}회 난이도:[어려움]')
                elif rank[r][2] == 4:
                    print(f'{r+1}위 {rank[r][1]} {rank[r][0]}회 난이도:[초고난도]')
        print()


    elif menu == 5:
        print('게임을 종료합니다.')
        break


    