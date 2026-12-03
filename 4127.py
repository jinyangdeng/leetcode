"""
Original question: https://leetcode.com/problems/maximum-billboard-revenue
切记: If I am idx i, and my next position after gap is j, then j's next position after gap is not necessarily my next position after 2 gaps.
For example, position = [1, 4, 5, 6], gap = 2. Idx 1's next position after 2 gaps is actually idx 2, but if I do (idx 0 -gap-> idx 1 -gap-> idx 3)

方法其实还并不是最优的
"""

from collections import deque
from functools import lru_cache


class Solution:
    def maxRevenue(self, positions: list[int], revenue: list[int], gap: int, boost: int) -> int:
        N = len(positions)
        nextStopAfterGap = [N] * N
        nextStopAfter2Gaps = [N] * N

        slidingWindow = deque([])
        for idx, position in enumerate(positions):
            while slidingWindow and slidingWindow[0][1] + gap <= position:
                prevIdx, _ = slidingWindow.popleft()
                nextStopAfterGap[prevIdx] = idx
            slidingWindow.append([idx, position])
        
        slidingWindow = deque([])
        for idx, position in enumerate(positions):
            while slidingWindow and slidingWindow[0][1] + 2 * gap <= position:
                prevIdx, _ = slidingWindow.popleft()
                nextStopAfter2Gaps[prevIdx] = idx
            slidingWindow.append([idx, position])
        

        @lru_cache(maxsize = None)
        def dp(idx, canDigital, hasDigital):
            if idx == N:
                return 0
            res = 0
            if canDigital == True and hasDigital == False:
                # Let me try to do digital    
                res = max(res, revenue[idx] * boost + dp(nextStopAfter2Gaps[idx], True, True))
            
            # I have used my digital opportunity, I can't use it again
            # Now, I can either:
            # 1. Skip this position, go to the next position
            # 2. Take this position, go to the next position after 1 gap
            # 3. Take this position, go to the next position after 2 gaps
            res = max(res, dp(idx + 1, canDigital, hasDigital))
            res = max(res, revenue[idx] + dp(nextStopAfterGap[idx], False, hasDigital))
            res = max(res, revenue[idx] + dp(nextStopAfter2Gaps[idx], True, hasDigital))
            return res

        return dp(0, True, False)


"""
from bisect import bisect_right
class Solution:
    def maxRevenue(self, positions: list[int], revenue: list[int], gap: int, boost: int) -> int:
        n=len(positions)
        no_dig = [0] * (n + 1)
        # I just used digital
        ended_dig = [0] * (n + 1)
        after_dig = [0] * (n + 1)
        
        for i in range(n):
            pos = positions[i]
            rev = revenue[i]
            
            idx_gap = bisect_right(positions, pos - gap, 0, i)
            idx_2gap = bisect_right(positions, pos - 2 * gap, 0, i)
            
            no_dig[i + 1] = max(no_dig[i], no_dig[idx_gap] + rev)
            ended_dig[i + 1] = max(ended_dig[i], no_dig[idx_2gap] + boost * rev)
            
            after_dig[i + 1] = max(
                after_dig[i],
                after_dig[idx_gap] + rev,
                ended_dig[idx_2gap] + rev
            )
            
        return max(no_dig[n], ended_dig[n], after_dig[n])
"""