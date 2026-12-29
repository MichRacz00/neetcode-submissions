class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        res = []

        def backtrack(combination, i):
            nonlocal res
            if len(combination) == k:
                res.append(combination.copy())
                return
            if i > n or len(combination) > k:
                return

            backtrack(combination, i + 1)

            combination.append(i)
            backtrack(combination, i + 1)
            combination.pop()
        
        backtrack([], 1)
        return res