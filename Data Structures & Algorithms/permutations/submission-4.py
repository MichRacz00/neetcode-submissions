class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        permutations = []

        for n in nums:
            if len(permutations) == 0:
                permutations.append([n])
                continue
            
            new_permutations = []
            for p in permutations:
                for i in range(len(p) + 1):
                    new_permutation = p.copy()
                    new_permutation.insert(i, n)
                    new_permutations.append(new_permutation)
            permutations = new_permutations
        
        return permutations
                