"""
Original problem: https://leetcode.com/problems/repeated-string-match
Worth re-doing

This is a great example to practice KMP and Rabin Karp
"""

from math import ceil


class Solution:
    def repeatedStringMatch(self, a: str, b: str) -> int:
        minLength = ceil(len(b) / len(a))
        if self.containsRK(a * minLength, b):
            return minLength
        elif self.containsKMP(a * (minLength + 1), b):
            return minLength + 1
        return -1

    # A Rabin Karp implementation
    def containsRK(self, original: str, target: str) -> bool:
        MOD = 1_000_000_007
        TARGET_LENGTH = len(target)
        BASE = 26
        BASE_LENGTH = pow(BASE, TARGET_LENGTH, MOD)

        targetHash = 0
        for char in target:
            targetHash = (targetHash + ord(char)) * BASE % MOD

        currentHash = 0
        for char in original[:TARGET_LENGTH]:
            currentHash = (currentHash + ord(char)) * BASE % MOD

        if currentHash == targetHash and original[:TARGET_LENGTH] == target:
            return True

        for idx in range(TARGET_LENGTH, len(original)):
            currentHash -= (ord(original[idx - TARGET_LENGTH]) * BASE_LENGTH)
            currentHash += ord(original[idx])
            currentHash *= BASE
            currentHash %= MOD

            if currentHash == targetHash and original[idx - TARGET_LENGTH+1:idx+1] == target:
                return True

        return False 

    def containsKMP(self, original: str, target: str) -> bool:
        def getLPS(pattern: str) -> list[int]:
            N = len(pattern)
            lps = [0] * N
            j = 0 # length of longest proper prefix of pattern[:i] that is also its suffix
            for i in range(1, N):
                while j > 0 and pattern[i] != pattern[j]:
                    j = lps[j - 1]
                if pattern[i] == pattern[j]:
                    j += 1
                lps[i] = j
            return lps

        lps = getLPS(target)
        # search
        j = 0
        # Difference 1: i now starts from 0
        for i in range(0, len(original)):
            while j > 0 and original[i] != target[j]:
                j = lps[j - 1]
            if original[i] == target[j]:
                j += 1
            # Difference 2: instead of recording, I check if end
            if j == len(target):
                return True
                # If I want to collect "starting points" of patterns:
                # res.append(i - j + 1)
                # j = lps[j - 1]
        return False
