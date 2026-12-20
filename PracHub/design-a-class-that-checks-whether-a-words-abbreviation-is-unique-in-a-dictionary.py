
from collections import defaultdict

class ValidWordAbbr:
    def __init__(self, dictionary):
        helper = defaultdict(set)
        for word in dictionary:
            if len(word) <= 2:
                abbr = word
            else:
                abbr = word[0] + str(len(word) - 2) + word[-1]
            helper[abbr].add(word)

        self.helper = dict()
        for key in helper:
            self.helper[key] = list(helper[key])

    def isUnique(self, word):
        if len(word) <= 2:
            abbr = word
        else:
            abbr = word[0] + str(len(word) - 2) + word[-1]
    
        # If no word in the dictionary has the same abbreviation
        if len(self.helper.get(abbr, [])) == 0:
            return True

        # If all words in the dictionary with the same abbreviation are the same as the given word
        if len(self.helper.get(abbr, [])) == 1 and self.helper.get(abbr, [])[0] == word:
            return True

        return False
