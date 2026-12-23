class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        subset = []

        def dfs(i):
            nonlocal res, subset
            if i >= len(nums):
                # reached the end of nums
                res.append(subset.copy())
                return
            dfs(i + 1)
            subset.append(nums[i])
            dfs(i + 1)
            subset.pop()

        dfs(0)
        return res