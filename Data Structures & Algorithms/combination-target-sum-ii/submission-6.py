class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        candidates = sorted(candidates)

        def backtrack(combination, i, cur_sum):
            if cur_sum == target:
                res.append(combination.copy())
                return
            if i >= len(candidates) or cur_sum > target:
                return

            combination.append(candidates[i])
            backtrack(combination, i + 1, cur_sum + candidates[i])
            combination.pop()

            while i + 1 < len(candidates) and candidates[i + 1] == candidates[i]:
                i += 1
            
            backtrack(combination, i + 1, cur_sum)

        backtrack([], 0, 0)
        return res