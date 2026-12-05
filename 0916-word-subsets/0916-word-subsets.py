
class Solution:
    def wordSubsets(self, words1: list[str], words2: list[str]) -> list[str]:
        required = [0] * 26

        # Find the maximum frequency required for each character
        for word in words2:
            count = [0] * 26

            for ch in word:
                count[ord(ch) - ord('a')] += 1

            for i in range(26):
                required[i] = max(required[i], count[i])

        result = []

        # Check each word in words1
        for word in words1:
            count = [0] * 26

            for ch in word:
                count[ord(ch) - ord('a')] += 1

            # Check whether word satisfies all requirements
            isUniversal = True

            for i in range(26):
                if count[i] < required[i]:
                    isUniversal = False
                    break

            if isUniversal:
                result.append(word)

        return result
  