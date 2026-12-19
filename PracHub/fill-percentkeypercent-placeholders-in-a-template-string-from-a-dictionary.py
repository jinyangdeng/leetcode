"""
Original problem: https://prachub.com/coding-questions/fill-percentkeypercent-placeholders-in-a-template-string-from-a-dictionary
"""

def substitute(text, mapping):
    helper = []
    res = []
    for char in text:
        if char == "%":
            helper.append(char)
            if len(helper) > 1 and helper[0] == "%":
                key = "".join(helper[1:-1])
                res.append(mapping[key])
                helper = []
        elif helper:
            helper.append(char)
        else:
            res.append(char)
    return "".join(res)
