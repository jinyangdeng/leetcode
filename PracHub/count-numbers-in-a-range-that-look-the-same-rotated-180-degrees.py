
"""
Original problem: https://prachub.com/coding-questions/count-numbers-in-a-range-that-look-the-same-rotated-180-degrees
"""

def strobogrammatic_in_range(low, high):
    return helper(int(high)) - helper(int(low) - 1)

# up to and including
def helper(limit: int):
    if limit <= 10:
        return sum([1 for e in [0, 1, 8] if e <= limit])
    res = 3
    even_length = [""]
    odd_length = ["0", "1", "8"]
    # Optimization: +2 is needed for PracHub not to throw exception
    while len(even_length[0]) + 2 <= len(str(limit)):
        new_even_length = []
        for element in even_length:
            new_even_length.append("0" + element + "0")
            new_even_length.append("1" + element + "1")
            new_even_length.append("8" + element + "8")
            new_even_length.append("6" + element + "9")
            new_even_length.append("9" + element + "6")
        new_odd_length = []
        for element in odd_length:
            new_odd_length.append("0" + element + "0")
            new_odd_length.append("1" + element + "1")
            new_odd_length.append("8" + element + "8")
            new_odd_length.append("6" + element + "9")
            new_odd_length.append("9" + element + "6")
        
        for element in new_even_length + new_odd_length:
            if len(element) > 1 and element.startswith("0"):
                continue
            if int(element) <= limit:
                res += 1

        even_length = new_even_length
        odd_length = new_odd_length 
    return res