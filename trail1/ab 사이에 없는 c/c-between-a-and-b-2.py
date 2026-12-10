a, b, c = map(int, input().split())

basic = False

for i in range(a, b+1):
    if i % c == 0: 
        basic = True
    
if basic:
    print('NO')
else:
    print('YES')