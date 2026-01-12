L = [[11,'이주형'], [6,'김유경'], [6,'김홍도'],[10,'오승민'],[5,'김진열'],[2,'안성호']]

L.sort()
for r in range(len(L)):
    if r < 5:
        print(f'{r+1}위 {L[r][1]} {L[r][0]}회')

        if L[r][0] == L[r+1][0]:
            L[r].reverse()
            L[r+1].reverse()
            print(L)


print((457 - 457//100 * 100) // 10)

