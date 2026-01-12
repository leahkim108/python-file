# 로또_def

import random

def history():
    global story
    for i in range(len(story)):     
        print(f'{i+1}회:', end=" ")
        for j in story[i][1]:
            print(j, end=" ")
        print()


def lotto(lotto, cnt):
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


def main():
    cnt = 0
    while True:
        c = int(input('1) 추첨 2) 반자동 3) 이력 보기 4) 종료: '))
        if c == 1:
            l = []
            lotto(l, cnt)

        elif c == 2:
            l = list(map(int, input().split()))
            lotto(l, cnt)

        elif c == 3:
            history()
                
        elif c == 4:
            print('종료되었습니다.')
            break

story = []
main()
