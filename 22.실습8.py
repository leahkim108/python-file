# 내장/외장 라이브러리
import random # 내장 라이브러리 
a = random.randint(1, 100) # 1부터 100까지 정수값 반환
print(a)

# 업앤다운

while True:
    s = int(input("1. 게임 시작 or 2. 게임 종료?:"))
    if s == 1:
        print("게임을 시작합니다.")
        number = random.randint(1, 100)
        cnt = 0
        while True:
            n = int(input('숫자를 입력하세요: '))
            if n < number:
                print('UP')
                cnt += 1
            elif n > number:
                print('DOWN')
                cnt += 1
            elif n == number:
                print(f'정답입니다! 숫자는 {number}이었고, 시도횟수는 {cnt}번이었습니다.')
                break

    elif s == 2:
        print("게임을 종료합니다.")
        break