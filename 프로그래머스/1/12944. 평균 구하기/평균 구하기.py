def solution(arr):
    answer = 0
    num = 0
    for i in range(len(arr)):
        num = num + arr[i]
    answer = num / len(arr)
    return answer