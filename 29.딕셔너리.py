# 딕셔너리

person = {'name1':'홍길동', 'age':22, 's':[1,2,3]}
print(person)
print(person['name1'])
student = {'name':'홍길동', 'age':20, 'grade':3}
print('이름 :', student['name'])

person['name1'] = '김병철'
person['이름'] = '김병철'
person['age'] = 1
print(person)

for k in person:
    print(k)         # key
    print(person[k]) # value

# 여러 학생 정보 관리
students = [
    {'name': '민수', 'score':80},
    {'name': '성민', 'score':60},
    {'name': '은혁', 'score':70}
]

for s in students:
    print(s['name'], s['score'])

total = 0
for s in students:
    total += s['score']
print('평균 점수: ', total/len(students))

student = {'name':'홍길동', 'age':20, 'grade':3}
if student['grade'] >= 3:
    student['result'] = '우수'

else:
    student['result'] = '보통'

print(student)


# keys / values/ items 자주 사용
student = {'name':'홍길동', 'age':20, 'grade':3}
print(student.keys())
print(student.values())
print(student.items())

for k, v in student.items():
    print(k,v)

# 딕셔너리 메서드

# 값 가져오기
print(student.get('age'))
print(student.get('name'))
print(student)

# 값 추가/갱신
print(student.update({'age':22, 'city': 'seoul'}))
print(student)

# 값 삭제1
a = student.pop('s')
print(a)
print(student)

# 값 삭제2 - 완전 삭제
del student["이름"]
print(student)


# 마지막 요소 삭제 - popitem()
k, v = student.popitem()
print(k, v)
print(student)

# 전체삭제 clear()
student.clear()
print(student)
print(len(student))

# 포함 여부 (키 기준) in
print('age' in student)