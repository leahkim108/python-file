# 행맨 게임 - 알파벳이랑 정답 같은 input으로 받음

import random
import os


filename = "rank.txt" 
# 쉬움: ~4 / 보통: 5~7 / 어려움: 8~

fruit = ['lemon', 'pear', 'melon', 'strawberry', 'dragonfruit', 'mango', 'kiwi', 'plum', 'fig', 'grape', 'orange', 'cherry', 'pineapple', 'raspberry']
animal = ['lion', 'wolf', 'frog', 'duck', 'zebra', 'panda', 'rabbit', 'giraffe', 'leopard', 'elephant', 'kangaroo', 'flamingo', 'squirrel', 'chimpanzee', 'crocodile']
country = ['peru', 'cuba', 'iran', 'laos', 'iraq', 'korea', 'japan', 'spain', 'italy', 'france', 'brazil', 'germany', 'singapore', 'thailand', 'protugal', 'argentina', 'australia']

rank = []



def category(cat, rank):
    if cat == 1:
        lst = fruit
    elif cat == 2:
        lst = animal
    elif cat == 3:
        lst = country


    while True:                    
        try:
            level = int(input('====난이도를 선택해주세요.====\n1) 쉬움 2) 보통 3) 어려움\n'))
        except ValueError:
            print('Error: 숫자만 입력해주세요.\n')
            continue

        life = 8
        if level == 1:
            f1 = []
            for f in range(len(lst)):
                if len(lst[f]) < 5:
                    f1.append(lst[f])

            a1 = random.choice(f1)
            reveal = ["_"]*len(a1)
            t = []
            while life > 0:
                
                life -= 1
                cnt = 8 - life
                try:
                    user = input('알파벳이나 정답을 입력해주세요: ')
                    
                except ValueError:
                    print('Error!')
                    continue
            
                if a1 == user:
                    print(f'🎉 정답입니다! 단어는 [{a1}]')
                    name = input('닉네임을 입력해주세요: ')
                    rank.append([cnt, name, level])
                    break

                elif len(user) == 1:      # 알파벳을 입력한 경우
                    
                    if user in a1:        # 알파벳 삽입
                        for i in range(len(a1)):
                            if a1[i] == user:
                                reveal[i] = user

                        if "_" not in reveal:
                            print(f'🎉 정답입니다! 단어는 [{a1}]')
                            name = input('닉네임을 입력해주세요: ')
                            rank.append([cnt, name, level])
                            break

                    else:
                        print('해당 알파벳이 포함되어 있지 않습니다.\n 목숨은 차감됩니다.')
                        
                    
                    t.append(user)
                    print('===============================')
                    print(f'[단어] {" ".join(reveal)}\n[남은 목숨] {life}\n[시도한 글자] {" ".join(t)}')
                    print('===============================')

                else:
                    print('❌틀렸습니다.\n 목숨은 차감됩니다.')

                if life == 0:
                    print(f'💀Game Over💀\n정답은 {a1}이었습니다!')
                    break

        if level == 2:
            f1 = []
            for f in range(len(lst)):
                if 4 < len(lst[f]) < 8:
                    f1.append(lst[f])

            a1 = random.choice(f1)
            reveal = ["_"]*len(a1)
            t = []
            while life > 0:
                
                life -= 1
                cnt = 8 - life

                try:
                    user = input('알파벳이나 정답을 입력해주세요: ')
                    
                except ValueError:
                    print('Error!')
                    continue
            
                if a1 == user:
                    print(f'🎉 정답입니다! 단어는 [{a1}]')
                    name = input('닉네임을 입력해주세요: ')
                    rank.append([cnt, name, level])
                    break

                elif len(user) == 1:      # 알파벳을 입력한 경우
                    
                    if user in a1:        # 알파벳 삽입
                        for i in range(len(a1)):
                            if a1[i] == user:
                                reveal[i] = user

                        if "_" not in reveal:
                            print(f'🎉 정답입니다! 단어는 [{a1}]')
                            name = input('닉네임을 입력해주세요: ')
                            rank.append([cnt, name, level])
                            
                            break

                    else:
                        print('해당 알파벳이 포함되어 있지 않습니다.\n 목숨은 차감됩니다.')
                        
                    
                    t.append(user)
                    print('===============================')
                    print(f'[단어] {" ".join(reveal)}\n[남은 목숨] {life}\n[시도한 글자] {" ".join(t)}')
                    print('===============================')

                else:
                    print('❌틀렸습니다.\n 목숨은 차감됩니다.')

                if life == 0:
                    print(f'💀Game Over💀\n정답은 {a1}이었습니다!')
                    break


        if level == 3:
            f1 = []
            for f in range(len(lst)):
                if len(lst[f]) > 7:
                    f1.append(lst[f])

            a1 = random.choice(f1)
            reveal = ["_"]*len(a1)
            t = []
            while life > 0:
                
                life -= 1
                cnt = 8 - life

                try:
                    user = input('알파벳이나 정답을 입력해주세요: ')
                    
                except ValueError:
                    print('Error!')
                    continue
            
                if a1 == user:
                    print(f'🎉 정답입니다! 단어는 [{a1}]')
                    name = input('닉네임을 입력해주세요: ')
                    rank.append([cnt, name, level])
                    break

                elif len(user) == 1:      # 알파벳을 입력한 경우
                    
                    if user in a1:        # 알파벳 삽입
                        for i in range(len(a1)):
                            if a1[i] == user:
                                reveal[i] = user

                        if "_" not in reveal:
                            print(f'🎉 정답입니다! 단어는 [{a1}]')
                            name = input('닉네임을 입력해주세요: ')
                            rank.append([cnt, name, level])
                            break

                    else:
                        print('해당 알파벳이 포함되어 있지 않습니다.\n 목숨은 차감됩니다.')
                        
                    
                    t.append(user)
                    print('===============================')
                    print(f'[단어] {" ".join(reveal)}\n[남은 목숨] {life}\n[시도한 글자] {" ".join(t)}')
                    print('===============================')

                else:
                    print('❌틀렸습니다.\n 목숨은 차감됩니다.')

                if life == 0:
                    print(f'💀Game Over💀\n정답은 {a1}이었습니다!')
                    break
    
        return  rank






def show_rank(rank):                                                          # 랭킹보기 모드 함수
    rank.sort()                                                               # 랭킹 시도횟수 기준 오름차순 정렬
    print("\n======= 랭킹 TOP 5 =======")
    for r in range(len(rank)):
        if r < 5:   # TOP5만 보여줌
            if rank[r][2] == 1:     # 난이도가 1일 경우
                print(f'{r+1}위 {rank[r][1]} {rank[r][0]}회 난이도:[쉬움]')     # 난이도 쉬움 표시
            elif rank[r][2] == 2:   # 난이도가 2일 경우
                print(f'{r+1}위 {rank[r][1]} {rank[r][0]}회 난이도:[보통]')     # 난이도 보통 표시
            elif rank[r][2] == 3:   # 난이도가 3일 경우
                print(f'{r+1}위 {rank[r][1]} {rank[r][0]}회 난이도:[어려움]')   # 난이도 어려움 표시
            
    print("\n==========================")




while True:
    try:
        menu = int(input('1) 게임시작 2) 랭킹 보기 3) 규칙 보기(help) 4) 관리자 모드 5) 종료: '))
    except ValueError:
        print('Error: 숫자만 입력해주세요.\n')
        continue


    if menu == 1:
        while True:
            try:
                select_cat = int(input('====카테고리를 선택하세요.====\n1) 과일 2) 동물 3) 나라'))

            except ValueError:
                print('Error: 숫자만 입력해주세요.\n')
                continue

            # 카테고리 과일일 때
            if select_cat == 1:
                rank = category(1, rank)
                break

            # 카테고리 동물일 때
            elif select_cat == 2:
                rank = category(2, rank)
                break

            # 카테고리 나라일 때
            elif select_cat == 2:
                rank = category(2, rank)
                break


    elif menu == 2:
        show_rank(rank)


                                
                                

                                


                        
                    



    elif menu == 5:
        print('게임을 종료합니다.')
        break
                    




