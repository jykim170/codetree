while True:
    s = int(input())
    if s < 25:
        print('Higher')
    elif s > 25:
        print('Lower')
    else:
        print('Good')
        break