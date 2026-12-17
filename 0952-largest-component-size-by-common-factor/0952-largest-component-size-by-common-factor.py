
class Solution:
    def largestComponentSize(self, nums: List[int]) -> int:
        parent = {}
        size = {}

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            rootX = find(x)
            rootY = find(y)

            if rootX != rootY:
                if size[rootX] < size[rootY]:
                    rootX, rootY = rootY, rootX

                parent[rootY] = rootX
                size[rootX] += size[rootY]

        for num in nums:
            parent[num] = num
            size[num] = 1

        factor_owner = {}

        for num in nums:
            x = num
            factor = 2

            while factor * factor <= x:
                if x % factor == 0:
                    if factor in factor_owner:
                        union(num, factor_owner[factor])
                    else:
                        factor_owner[factor] = num

                    while x % factor == 0:
                        x //= factor

                factor += 1

            if x > 1:
                if x in factor_owner:
                    union(num, factor_owner[x])
                else:
                    factor_owner[x] = num

        return max(size[find(num)] for num in nums)
   