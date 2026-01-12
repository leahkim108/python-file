# while문을 사용해서 
# 1을 누르면 "게임 시작"
# 2를 누르면 "게임 종료"

""" num = 1
while True:
    if num == 2:
        print("게임 종료")
        break
    num += 1
    print("게임 시작") """



while True:
    num = int(input("1. 게임 시작 or 2. 게임 종료?:")) # 재할당
    if num == 2:
        print("게임을 종료합니다.")
        break
    elif num == 1:
        print("게임을 시작합니다.")







