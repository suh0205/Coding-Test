def solution(n):
    sum = 0
    if(1 <= n <= 100):
        while(n % 2 == 1):
            sum += n
            n -= 2
            if(n < 0):
                return sum
        while(n % 2 == 0):
            sum += n ** 2
            n -= 2
            if(n == 0):
                return sum