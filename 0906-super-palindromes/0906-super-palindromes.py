
class Solution:
    def superpalindromesInRange(self, left: str, right: str) -> int:

        def isPalindrome(num):
            s = str(num)
            return s == s[::-1]

        l = int(left)
        r = int(right)
        count = 0

        for i in range(1, 100000):
            s = str(i)

            # Generate odd-length palindrome
            p = int(s + s[-2::-1])
            square = p * p

            if l <= square <= r and isPalindrome(square):
                count += 1

            # Generate even-length palindrome
            p = int(s + s[::-1])
            square = p * p

            if l <= square <= r and isPalindrome(square):
                count += 1

        return count
