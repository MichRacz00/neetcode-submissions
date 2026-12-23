class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = [[]]

        for n in nums:
            new_res = []
            for subset in res:
                new_res.append(subset[:])
                subset.append(n)
                new_res.append(subset)
            res = new_res

        return res