"""
Original problem: https://prachub.com/coding-questions/reformat-a-license-key-into-uppercase-groups-of-k-characters
"""

def format_license_key(s, k):
    removed_dash = "".join([char for char in s if char != "-"])
    removed_dash = removed_dash.upper()
    removed_dash = removed_dash[::-1]

    helper = []
    for i in range(0, len(removed_dash), k):
        helper.append(removed_dash[i:i+k][::-1])
    helper = helper[::-1]

    return "-".join(helper)
