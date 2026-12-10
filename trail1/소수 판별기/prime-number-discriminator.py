# 소수 판별기
# 소수는 1보다 큰 자연수 중 1과 자기 자신만을 약수로 가지는 수입니다.

N = int(input())

cnt = 0
for i in range(2, N):
    if N % i == 0:
        cnt += 1

if cnt:
    print('C')
else:
    print('P')