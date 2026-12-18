"""
Original problem: https://prachub.com/coding-questions/fewest-domino-rotations-to-make-the-top-or-bottom-row-a-single-value
"""


def min_domino_rotations(tops, bottoms):
    candidates = set([tops[0], bottoms[0]])

    for t, b in zip(tops, bottoms):
        new_candidates = set([t, b])
        candidates = candidates.intersection(new_candidates)
        if len(candidates) == 0:
            return -1
    
    res = len(tops)
    for candidate in candidates:
        # make the top like this
        res = min(res, len(tops) - sum(1 if e == candidate else 0 for e in tops))

        # make the bottom like this
        res = min(res, len(bottoms) - sum(1 if e == candidate else 0 for e in bottoms))

    return res