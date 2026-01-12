# 구구단
# for문 연산을 위해서 작성하고
# input을 통해서 몇 단 입력할까요?
# 출력 
# > 2 X 1 = 2 
# ...
# 2 X 9 = 18

m = int(input())
for i in range(1, 10):
    print(f'{m} X {i} = {m*i}')
