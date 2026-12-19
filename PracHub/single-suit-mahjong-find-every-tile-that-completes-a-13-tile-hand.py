"""
Original problem: https://prachub.com/coding-questions/single-suit-mahjong-find-every-tile-that-completes-a-13-tile-hand
Worth re-doing
"""
def winning_tiles(hand):
    res = []

    cnt = [0] * 10
    for tile in hand:
        cnt[tile] += 1

    def splittable(count):
        for idx in range(len(count)):
            if count[idx] < 0:
                return False
            count[idx] %= 3

            if count[idx]:
                if idx > 7:
                    return False
                count[idx + 2] -= count[idx]
                count[idx + 1] -= count[idx]
                count[idx] = 0
        return all(element == 0 for element in count)

    def evaluate(count):
        c = count[:]
        for idx in range(10):
            if c[idx] >= 2:
                c[idx] -= 2
                if splittable(c[:]):
                    return True
                c[idx] += 2
        return False


    for i in range(1, 10):
        # My mistake: No value appears more than 4 times in `hand`.
        # Originally, I did not have this check
        if cnt[i] == 4:
            continue
        cnt[i] += 1
        if evaluate(cnt):
            res.append(i)
        cnt[i] -= 1
    return res


"""
# Original approach
def winning_tiles(hand):
    res = []

    cnt = [0] * 10
    for tile in hand:
        cnt[tile] += 1

    def splittable(count):
        if all(element == 0 for element in count):
            return True
        for idx in range(10):
            if count[idx] >= 3:
                count[idx] -= 3
                if splittable(count):
                    count[idx] += 3
                    return True
                count[idx] += 3
        
        for idx in range(1, 8):
            if count[idx] >= 1 and count[idx + 1] >= 1 and count[idx + 2] >= 1:
                count[idx] -= 1
                count[idx + 1] -= 1
                count[idx + 2] -= 1
                if splittable(count):
                    count[idx] += 1
                    count[idx + 1] += 1
                    count[idx + 2] += 1
                    return True
                count[idx] += 1
                count[idx + 1] += 1
                count[idx + 2] += 1

        return False

    def evaluate(count):
        for idx in range(10):
            if count[idx] >= 2:
                count[idx] -= 2
                if splittable(count):
                    count[idx] += 2
                    return True
                count[idx] += 2
        return False

    for i in range(1, 10):
        # My mistake: No value appears more than 4 times in `hand`.
        # Originally, I did not have this check
        if cnt[i] == 4:
            continue
        cnt[i] += 1
        if evaluate(cnt):
            res.append(i)
        cnt[i] -= 1
    return res

"""