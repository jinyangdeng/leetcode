"""
Original problem: https://leetcode.com/problems/find-substring-with-given-hash-value

要了解 Rabin Karp + 很仔细 
"""

class Solution:
    def subStrHash(self, s: str, power: int, modulo: int, k: int, hashValue: int) -> str:
        MOD = modulo
        LENGTH = k
        BASE = power
        BASE_LENGTH = pow(BASE, LENGTH, MOD)

        current_hash = 0
        # MISTAKE 1: Tried range(len(s) - k, len(s)), which ended up giving leftmost element highest power
        for i in range(len(s) - 1, len(s) - k - 1, -1):
            current_hash = (current_hash * BASE) % MOD
            current_hash = (current_hash + self.val(s[i])) % MOD

        res = ""
        if current_hash == hashValue:
            # MISTAKE 2: Tried return s[len(s) - k:]. The question wants first substring, but we are traversing from right to left
            res = s[len(s) - k:]

        for i in range(len(s) - k - 1, -1, -1):
            current_hash = (current_hash * BASE) % MOD
            current_hash = (current_hash - self.val(s[i + k]) * BASE_LENGTH) % MOD
            current_hash = (current_hash + self.val(s[i])) % MOD

            if current_hash == hashValue:
                # MISTAKE 3: Tried return s[i:i+k]. The question wants first substring, but we are traversing from right to left
                # return s[i:i+k]
                res = s[i:i+k]
        return res

    def val(self, c: str):
        return ord(c) - ord('a') + 1


"""
# A faulty approach, because p^k - p^1 != p^(k-1)
class Solution:
    def subStrHash(self, s: str, power: int, modulo: int, k: int, hashValue: int) -> str:
        MOD = modulo
        LENGTH = k
        BASE = power
        BASE_LENGTH = pow(BASE, LENGTH, MOD)

        constant_power = 0
        current_hash = 0
        for i in range(k):
            constant_power = (constant_power + self.val(s[i]) * BASE_LENGTH) % MOD
            current_hash = (current_hash + self.val(s[i])) * BASE % MOD

        # The question wants               val(s[0]) * p^0 + val(s[1]) * p^1 + ... + val(s[k-1]) * p^(k-1)
        # I have constant_power            val(s[0]) * p^k + val(s[i]) * p^k + ... + val(s[k-1]) * p^k
        # and current_hash                 val(s[0]) * p^k + val(s[i]) * p^(k-1) . + val(s[k-1]) * p^1
        resultant_hash = (constant_power - current_hash) % MOD
        if resultant_hash == hashValue:
            return s[:k]

        for i in range(k, len(s)):
            idxToRemove = i - k
            constant_power = (constant_power - self.val(s[idxToRemove]) * BASE_LENGTH) % MOD
            current_hash = (current_hash - self.val(s[idxToRemove]) * BASE_LENGTH)% MOD

            idxToAdd = i
            constant_power = (constant_power + self.val(s[idxToAdd]) * BASE_LENGTH) % MOD
            current_hash = current_hash + self.val(s[idxToAdd])
            current_hash *= BASE
            current_hash %= MOD

            resultant_hash = (constant_power - current_hash) % MOD
            if resultant_hash == hashValue:
                return s[i - k + 1:i+1]

    def val(self, c: str):
        return ord(c) - ord('a') + 1
"""