"""
Original problem: https://leetcode.com/problems/count-primes
"""

class Solution:
    def countPrimes(self, n: int) -> int:
        if n <= 1:
            return 0
        isPrime = [True] * n
        isPrime[0] = False
        isPrime[1] = False
        for factor in range(2, int(n ** 0.5) + 1):
            if isPrime[factor] != True:
                continue
            start = factor
            while start + factor < n:
                start += factor
                isPrime[start] = False
        return sum(isPrime)