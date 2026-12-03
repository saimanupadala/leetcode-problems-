
from collections import Counter
from math import gcd

class Solution:
    def hasGroupsSizeX(self, deck):
        freq = Counter(deck)

        g = 0

        for count in freq.values():
            g = gcd(g, count)

        return g >= 2
