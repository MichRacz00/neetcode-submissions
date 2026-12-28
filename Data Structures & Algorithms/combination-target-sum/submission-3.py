class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []

        def backtrack(combination, cur_sum, i):
            nonlocal res
            if cur_sum > target:
                return
            if i >= len(nums):
                return
            if cur_sum == target:
                res.append(combination.copy())
                return

            backtrack(combination, cur_sum, i + 1)

            cur_num = nums[i]
            combination.append(cur_num)

            backtrack(combination, cur_sum + cur_num, i)
            #backtrack(combination, cur_sum + cur_num, i + 1)

            combination.pop()

        backtrack([], 0, 0)
        return res