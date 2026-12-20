"""
Original problem: https://prachub.com/coding-questions/evenings-needed-to-read-chapters-in-order-under-nightly-time-budgets
"""


def evenings_needed(chapter, evening):
    chapterPtr = 0
    eveningPtr = 0
    while chapterPtr < len(chapter) and eveningPtr < len(evening):
        if chapter[chapterPtr] > evening[eveningPtr]:
            eveningPtr += 1
            continue
        evening[eveningPtr] -= chapter[chapterPtr]
        chapterPtr += 1
    
    if chapterPtr == len(chapter):
        # Return 1-based number
        return eveningPtr + 1
    return -1
    