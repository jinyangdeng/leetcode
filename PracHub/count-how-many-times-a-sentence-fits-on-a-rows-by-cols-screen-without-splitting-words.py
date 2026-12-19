"""
Original problem: https://prachub.com/coding-questions/count-how-many-times-a-sentence-fits-on-a-rows-by-cols-screen-without-splitting-words
"""

def count_sentence_fits(sentence, rows, cols):
    lengths = [len(word) + 1 for word in sentence]
    total_length = sum(lengths)
    res = 0
    ptr = 0
    for row in range(rows):
        remaining = cols + 1

        # Let me try to close remaining
        while ptr < len(lengths) and lengths[ptr] <= remaining:
            remaining -= lengths[ptr]
            ptr += 1

        if ptr == len(lengths):
            ptr = 0
            res += 1

        # Let me gallop
        num_complete_sentences = remaining // total_length
        res += num_complete_sentences
        remaining -= (num_complete_sentences * total_length)

        # Let me use remaining use to start
        while ptr < len(lengths) and lengths[ptr] <= remaining:
            remaining -= lengths[ptr]
            ptr += 1

    return res
