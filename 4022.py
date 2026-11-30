"""
Original question: https://leetcode.com/problems/k-th-digit-in-infinite-string
被自己的解法丑哭了
Don't be afraid to mutate the input
这个题目是 1-indexed，因此要先 -1 
"""


class Solution:
    def kthDigit(self, k: int) -> int:
        k -= 1

        width, start_of_range, size_of_range = 1, 1, 9

        while k >= width * size_of_range:
            k -= width * size_of_range
            width += 1
            start_of_range *= 10
            size_of_range *= 10
        
        offset, index = divmod(k, width)
        number = start_of_range + offset

        blockIdx, idxInBlock = divmod(number, 10)
        # If block is descending 
        if blockIdx % 2 == 1:
            endOfBlock = blockIdx * 10 + 9
            number = endOfBlock - idxInBlock
        
        return int(str(number)[index])

