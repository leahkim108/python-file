
# global 쓰면 전역변수 됨 (함수 안에서도)


save = []
def lott():
	global save
    # save를 어디서 쓰는지 함수만 봐서는 “밖에 뭐가 있겠지”가 됨
    save.append([1,2,3,4,5,6])
############################################
save = []
def lott():
    # global 없이도 동작함(수정이기 때문)
    save.append([1, 2, 3, 4, 5, 6])
############################################
save = [[1,2,3,4,5,6]]

def reset_wrong():
    save = []   #지역변수 생성(전역 save는 그대로)

reset_wrong()
print(save)  # [[1,2,3,4,5,6]]  그대로 남음


save = [[1,2,3,4,5,6]]

def reset_ok():
    global save
    save = []   # ✅ 전역 save를 재할당(초기화)

reset_ok()
print(save)  # []
############################################

lott()
print(save)  # [[1,2,3,4,5,6]]
    

save = []
def lott(save):
    # save가 뭔지, 어디서 오는지 명확
    save.append([1,2,3,4,5,6])
    print(save)