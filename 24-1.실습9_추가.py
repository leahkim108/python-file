""" 1. 관리자 모드 기능 1개 랭킹 초기화 / 1개는 임의 기능 추가
2. 도움말 -> 설명서
3. 힌트 -> 십의 자리(반환) 반복횟수 3번/5번 -> 십의 자리/기능 추가 """




import random

초고난도 = 0
rank = []
while True:

    menu = int(input('1) 게임 시작 2) 랭킹 보기 3) 도움말 4) 관리자 모드 5) 게임 종료 :'))
    if menu == 1:
        while True:
            cnt = 0
            if 초고난도 == 0:
                level = int(input('난이도를 선택하세요 1)[쉬움] 2)[보통] 3)[어려움] :'))
            elif 초고난도 == 1:
                level = int(input('난이도를 선택하세요 1)[쉬움] 2)[보통] 3)[어려움] 4)[초고난도] :'))

            if level == 1:
                num = random.randint(1, 50)
                while True:
                    n = int(input('숫자를 입력하세요: '))
                    cnt += 1
                    if num < n:
                        print('DOWN')
                        if cnt == 5:
                            print(f'힌트: 10의 자리 수는 {num//10}입니다.')
                    elif num > n:
                        print('UP')
                        if cnt == 5:
                            print(f'힌트: 10의 자리 수는 {num//10}입니다.')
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
                        if cnt == 5:
                            print(f'힌트: 10의 자리 수는 {num//10}입니다.')
                    elif num > n:
                        print('UP')
                        if cnt == 5:
                            print(f'힌트: 10의 자리 수는 {num//10}입니다.')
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
                        if cnt == 5:
                            print(f'힌트: 100의 자리 수는 {num//100}입니다.')
                        elif cnt == 8:
                            print(f'힌트: 10의 자리 수는 {((num - num//100 * 100) // 10)}입니다.')
                    elif num > n:
                        print('UP')
                        if cnt == 5:
                            print(f'힌트: 100의 자리 수는 {num//100}입니다.')
                        elif cnt == 8:
                            print(f'힌트: 10의 자리 수는 {((num - num//100 * 100) // 10)}입니다.')
                    else:
                        print(f'정답입니다! 숫자는 {num}이었고, 시도횟수는 {cnt}번이었습니다.')
                        name = input('이름을 입력해주세요: ')
                        rank.append([cnt, name, level])
                        break
                
            elif level == 4:
                num = random.randint(1, 1000)
                while True:
                    n = int(input('숫자를 입력하세요: '))
                    cnt += 1
                    if num < n:
                        print('DOWN')
                        if cnt == 5:
                            print(f'힌트: 100의 자리 수는 {num//100}입니다.')
                        elif cnt == 8:
                            print(f'힌트: 10의 자리 수는 {((num - num//100 * 100) // 10)}입니다.')
                    elif num > n:
                        print('UP')
                        if cnt == 5:
                            print(f'힌트: 100의 자리 수는 {num//100}입니다.')
                        elif cnt == 8:
                            print(f'힌트: 10의 자리 수는 {((num - num//100 * 100) // 10)}입니다.')
                    else:
                        print(f'정답입니다! 숫자는 {num}이었고, 시도횟수는 {cnt}번이었습니다.')
                        name = input('이름을 입력해주세요: ')
                        rank.append([cnt, name, level])
                        초고난도 = 0
                        break

            re = input('다시 도전하시겠습니까?(Y/N) :')
            if re == 'Y':
                continue
            elif re == 'N':
                break
        #print(rank)
        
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



    elif menu == 3:
        des = int(input('1) 사용 방법 2) 문의하기'))
        if des == 1:
            print('[메뉴 설명]')
            print('1. 업앤다운 게임을 시작합니다.')
            print('2. TOP5 랭킹이 나타납니다.')
            print('3. 메뉴 설명이 나타나요. 지금 이거! 전화문의도 가능합니다:)')
            print('4. 랭킹을 초기화할 수 있어요. (히든 메뉴도 있어요!)')
            print('5. 게임을 종료합니다.')
        elif des == 2:
            print('고객 센터 전화번호: 02)12345678')

    elif menu == 4:
        reset = input('랭킹을 초기화하시겠습니까? (Y/N): ')
        if reset == 'Y':
            rank = []
        elif reset == "N":
            hidden = input('히든 메뉴를 확인하시겠습니까? (Y/N): ')
            if hidden == "Y":
                add_level = input('히든: 초고난도를 추가할까요? (Y/N): ')
                if add_level == "Y":
                    초고난도 = 1
            elif hidden == "N":
                continue
                

    elif menu == 5:
        print('게임을 종료합니다.')
        break

