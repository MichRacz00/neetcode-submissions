class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        permutations = [[]]

        for n in nums:
            new_perms = []
            for perm in permutations:
                new_perms.append(perm[:])
                perm.append(n)
                new_perms.append(perm)
            permutations = new_perms
        
        permutations = permutations[1:]
        res = 0
        for p in permutations:
            xor = 0
            for n in p:
                xor = xor ^ n
            res += xor

        return res