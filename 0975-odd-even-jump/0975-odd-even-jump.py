class Solution:
    def oddEvenJumps(self, arr: List[int]) -> int:
        n = len(arr)

        next_higher = [0] * n
        next_lower = [0] * n

        stack = []

        for i in sorted(range(n), key=lambda x: arr[x]):
            while stack and i > stack[-1]:
                next_higher[stack.pop()] = i
            stack.append(i)

        stack = []

        for i in sorted(range(n), key=lambda x: -arr[x]):
            while stack and i > stack[-1]:
                next_lower[stack.pop()] = i
            stack.append(i)

        odd = [False] * n
        even = [False] * n

        odd[-1] = True
        even[-1] = True

        for i in range(n - 2, -1, -1):
            odd[i] = even[next_higher[i]] if next_higher[i] else False
            even[i] = odd[next_lower[i]] if next_lower[i] else False

        return sum(odd) 