"""
Original question: https://leetcode.com/problems/prime-subset-selection-i
原本想做
    sieve = [[] for _ in range(n + 1)]
    for i in range(2, n + 1):
        if len(sieve[i]) != 0:
            continue
        start = i
        while start < len(sieve):
            sieve[start].append(i)
            start += i
    
    primes = []
    for i in range(2, n + 1):
        if sieve[i] == [i]:
            primes.append(i)
但我们感兴趣的其实是一个数字是否是 prime, 而非它的所有 factors
因此把 sieve 改成 isPrime 就好了

另外两个优化
1. for j in range(i+i, n + 1, i) -> for j in range(i*i, n + 1, i)：从 5293 ms 减到 4822 ms
2. for i in range(2, n + 1) -> for i in range(2, int(n ** 0.5) + 1)：从 4822 ms 减到 3360 ms
"""


class Solution:
    def maxPrimes(self, n: int, s: int) -> list[int]:
        isPrime = [True] * (n + 1)
        isPrime[0] = False
        isPrime[1] = False
        for i in range(2, int(n ** 0.5) + 1):
            if isPrime[i] == False:
                continue
            start = i + i
            for j in range(i*i, n + 1, i):
                isPrime[j] = False

        primes = [idx for idx, val in enumerate(isPrime) if val == True]

        res = []
        ssum = 0
        for p in primes:
            if ssum + p > s:
                break
            res.append(p)
            ssum += p
        
        return res
