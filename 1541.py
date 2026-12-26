"""
Original problem: https://leetcode.com/problems/minimum-insertions-to-balance-a-parentheses-string
Worth re-doing

刷题的时候养成了碰到 parenthesis 就会想到 stack 的习惯，但在这里，stack 其实是非常不优雅的
"""

class Solution:
    def minInsertions(self, s: str) -> int:
        res = 0
        openLeftBrackets = 0
        idx = 0
        while idx < len(s):
            char = s[idx]
            if char == "(":
                openLeftBrackets += 1
            else:
                # 我后面还有一个 )
                if idx + 1 < len(s) and s[idx + 1] == ")":
                    # 我左边有至少一个 (, 正好能形成 (, 我的), 后面的)
                    if openLeftBrackets > 0:
                        openLeftBrackets -= 1
                    # 我左边没有 (, 所以只能在我左侧添加 (
                    else:
                        res += 1
                    idx += 1
                # 我后面没有 )
                # 我左边还有 (, 那我在我后面加一个 )
                elif openLeftBrackets > 0:
                    openLeftBrackets -= 1
                    res += 1
                # 我左边没有 (，右边也没有 )
                else:
                    res += 2

            idx += 1

        return res + openLeftBrackets * 2

# class Solution:
#     def minInsertions(self, s: str) -> int:
#         stack = []

#         def clear(s):
#             needed = 0
#             while len(s) != 0:
#                 # There are )), I just need to add a (
#                 if len(s) >= 2 and s[-2] == ")" and s[-1] == ")":
#                     needed += 1
#                     s.pop()
#                     s.pop()
#                 # There are (), I just need to add a )
#                 elif len(s) >= 2 and s[-1] == "(" and s[-1] == ")":
#                     needed += 1
#                     s.pop()
#                     s.pop()
#                 # There is (, I need ), )
#                 elif len(s) >= 1 and s[-1] == "(":
#                     needed += 2
#                     s.pop()
#                 # There is ), I need (, )
#                 elif len(s) >= 1 and s[-1] == ")":
#                     needed += 2
#                     s.pop()
#             return needed
                
#         res = 0
#         for char in s:
#             if char == "(":
#                 stack.append(char)
#             else:
#                 if stack == [")"]:
#                     stack = []
#                     res += 1
#                 elif len(stack) >= 2 and stack[-2] == "(" and stack[-1] == ")":
#                     stack.pop()
#                     stack.pop()
#                 else:
#                     stack.append(char)

#         res += clear(stack)
#         return res