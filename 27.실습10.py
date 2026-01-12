# 로또번호 추출기
import random

lotto = []
a = random.randint(1, 45)

# 중복 없이


# 멤버쉽 연산자 in/not in
a = 40
b = [12, 40, 45]

if a in b: # 포함되어있다면
    print('있다')
else:
    print('없다')

if a not in b: # 포함되어있지 않다면
    print('없다')
else:
    print('있다')



cnt = 0
story = []

while True:
    c = int(input('1) 추첨 2) 반자동 3) 이력 보기 4) 종료: '))
    if c == 1:
        lotto = []
        while len(lotto) < 6:
            a = random.randint(1, 45)
            if a not in lotto:
                lotto.append(a)
                lotto.sort()
        for i in lotto:
            print(i, end=" ")
        print()
        cnt += 1
        story.append([cnt, lotto])

    elif c == 2:
        lotto = list(map(int, input().split()))
        while len(lotto) < 6:
            a = random.randint(1, 45)
            if a not in lotto:
                lotto.append(a)
                lotto.sort()
        for i in lotto:
            print(i, end=" ")
        print()
        cnt += 1
        story.append([cnt, lotto])

    elif c == 3:
        for i in range(len(story)):     
            print(f'{story[i][0]}회:', end=" ")
            for j in story[i][1]:
                print(j, end=" ")
            print()
            
    elif c == 4:
        print('종료되었습니다.')
        break
