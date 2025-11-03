n = int(input())
ls = [[] for _ in range(n)]

for i in range(n):
    val1, val2 = map(int, input().split())
    ls[i].extend([val1,val2])
cr = 0
mx = 0
for l in ls:
    a = l[0]
    b = l[1]

    cr -=a 
    cr +=b

    if cr>mx:
        mx = cr
 
print(mx)
