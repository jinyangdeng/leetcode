"""
Original problem: https://leetcode.com/problems/guess-the-word
Randomized algorithm
用 random 的方式选出 chosen, 而非每次都取 words[0]
不适合重做
"""


# """
# This is Master's API interface.
# You should not implement it, or speculate about its implementation
# """
# class Master:
#     def guess(self, word: str) -> int:

from typing import List
import random

class Solution:
    def findSecretWord(self, words: List[str], master: 'Master') -> None:
        def similarity(word1, word2):
            return sum(char1 == char2 for char1, char2 in zip(word1, word2))
        
        while len(words) > 0:
            chosen = random.choice(words)
            numMatch = master.guess(chosen)
            if numMatch == len(chosen):
                break

            words = [word for word in words if similarity(chosen, word) == numMatch]
