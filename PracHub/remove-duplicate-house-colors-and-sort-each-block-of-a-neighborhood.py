"""
Original problem: https://prachub.com/coding-questions/remove-duplicate-house-colors-and-sort-each-block-of-a-neighborhood
"""

def shuffle_neighborhood(blocks):
    return [sorted(list(set(block))) for block in blocks]
