"""
Original problem: https://prachub.com/coding-questions/minimum-button-presses-to-set-a-microwave-timer
Quite a brainteaser
"""

def min_button_presses(target):
    if target <= 9:
        return 2
    if target <= 99:
        return 3
    # 9 minutes 99 seconds
    # Mistake: Originally, I put 999
    if target <= 639:
        return 4
    return 5