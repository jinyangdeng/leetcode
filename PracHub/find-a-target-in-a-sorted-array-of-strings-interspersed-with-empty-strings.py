"""
Original problem: https://prachub.com/coding-questions/find-a-target-in-a-sorted-array-of-strings-interspersed-with-empty-strings
"""

def search_string(strings, target):
    left, right = 0, len(strings) - 1
    while left < right:
        mid = (left + right) // 2

        if strings[mid] == "":
            rrange = 1
            while left + rrange <= mid or mid + rrange <= right:
                if mid - rrange >= left and strings[mid - rrange] != "":
                    mid = mid - rrange
                    break
                if mid + rrange <= right and strings[mid + rrange] != "":
                    mid = mid + rrange
                    break
                rrange += 1

        # My replacement failed to find a new mid
        if strings[mid] == "":
            return -1

        # Mistake: I didn't cater for this edge case, because
        # what if ["", "apple"], "apple"?
        # my mid will go to 1, which is my right
        # later on, I will set to right = mid, and that's how we get stuck in a loop
        if mid == right:
            left = mid
            break

        if strings[mid] < target:
            left = mid + 1
        else:
            right = mid

    if strings[left] == target:
        return left
    return -1
