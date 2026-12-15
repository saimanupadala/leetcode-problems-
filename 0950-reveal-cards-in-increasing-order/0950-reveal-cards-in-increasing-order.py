
from collections import deque

class Solution:
    def deckRevealedIncreasing(self, deck):
        deck.sort()
        
        q = deque(range(len(deck)))
        ans = [0] * len(deck)

        for card in deck:
            i = q.popleft()
            ans[i] = card

            if q:
                q.append(q.popleft())

        return ans
