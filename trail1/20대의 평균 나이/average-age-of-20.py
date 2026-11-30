s = 0 
cnt = 0
while True:
    age = int(input())
    if 20 <= age < 30:
        cnt += 1 
        s += age   
    else:
        break

if cnt > 0:
    print(f'{(s/cnt):.2f}')