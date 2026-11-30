def solution(x):
    answer = True
    digit = sum(int(d) for d in str(x))
    if x % digit == 0:
        answer = True
    else:
        answer = False
    return answer