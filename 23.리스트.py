# 자료구조 - 리스트/튜플/딕셔너리/셋
nums = [1, 2, 3] # 리스트 : 순서가 있고, 값을 바꿀 수 있다.
nums = (1, 2, 3) # 튜플 : 순서가 있지만, 값을 바꿀 수는 없다.
person = {'name1': '김유경', 'name2': '홍길동'} # 딕셔너리: 키:값 - 키로 불러옴
u = {1,2,3} # 셋 : 중복을 허용하지 않는 구조

# 리스트
nums = [1, 2, 3]
print(nums[1])

nums[2] = 25
print(nums)

nums2 = [34, 23, 78]
print(nums+nums2)
print(nums*3)

print(type(nums))
# 구조 변경
for n in nums2:
    print(n*3)

for n in range(len(nums2)):
    print(nums[n]*4)

# 리스트 슬라이싱
a = [10,20,30,40,50]
print(a[1:4])
print(a[:4])
print(a[2:])
print(a[::2])
print(a[::-1])


scores = [70, 75, 65, 43, 14]
r_scores = scores[-3:]
print(r_scores)
# 시간복잡도 공간복잡도


# 리스트 메서드 - 도구, 방법
# 리스트.메서드()
nums = []
# nums = 0
nums.append('김병철')
nums.append(12)
nums.append([10, 20])
print(nums) 
# 2차원 리스트 ['김병철', 12, [10, 20]]
print(nums[2][1])
nums.insert(0, 20)
print(nums)
nums.extend([10, 20]) # 값 그대로 넣기 (대괄호 X)
nums.extend('김병철') # 문자 분할됨
print(nums)

scores = [70, 75, 65, 43, 14]
for s in scores:
    if s >= 75:
        nums.append(s)
print(nums)

# 삭제 - [20, '김병철', 12, [10, 20], 10, 20, '김', '병', '철', 75]
nums.remove(20) # 지정값 삭제 (근데 앞에서부터 하나씩)
print(nums)
# 삭제2 - pop() 인덱스로 삭제 및 반환
last = nums.pop(2) # 저장 후 삭제
nums.pop(3) # 바로 삭제
print(last)
print(nums)
# 삭제3 - del : 아예 지우기/ 재사용 불가
del nums[0]
print(nums)
# 삭제4
""" nums.clear()
print(nums) """

# 리스트 길이 확인 - len
print(len(nums))

# 개수(탐색) - count
print(nums.count(12))

# 위치 찾기(탐색) - index
print(nums.index(12))

# 순서 정렬 - sort()
nums = [30, 10, 20]
# nums.sort(reverse=True) # False 오른차순/True 내림차순
print(nums)

# 뒤집기 - reverse()
nums.reverse() # 뒤집기
print(nums)



