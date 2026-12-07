
class Solution:
    def threeEqualParts(self, arr):
        n = len(arr)
        ones = arr.count(1)

        # All zeros
        if ones == 0:
            return [0, 2]

        # Cannot divide ones equally
        if ones % 3 != 0:
            return [-1, -1]

        k = ones // 3

        # Find the starting index of each part
        i1 = i2 = i3 = -1
        count = 0

        for i in range(n):
            if arr[i] == 1:
                count += 1

                if count == 1:
                    i1 = i
                elif count == k + 1:
                    i2 = i
                elif count == 2 * k + 1:
                    i3 = i

        # Compare the three parts
        while i3 < n:
            if arr[i1] != arr[i2] or arr[i2] != arr[i3]:
                return [-1, -1]

            i1 += 1
            i2 += 1
            i3 += 1

        return [i1 - 1, i2]
