
from bisect import bisect_right

class TopVotedCandidate:

    def __init__(self, persons, times):
        self.times = times
        self.leaders = []

        votes = {}
        leader = -1
        max_votes = 0

        for person in persons:
            votes[person] = votes.get(person, 0) + 1

            # Most recent vote wins in a tie
            if votes[person] >= max_votes:
                max_votes = votes[person]
                leader = person

            self.leaders.append(leader)

    def q(self, t):
        index = bisect_right(self.times, t) - 1
        return self.leaders[index]
