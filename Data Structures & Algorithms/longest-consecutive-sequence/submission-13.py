class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        all_nums = set(nums)
        seq_len = 0

        for n in all_nums:
            if n - 1 not in all_nums:
                cur_seq_len = 1
                m = n
                while m + 1 in all_nums:
                    cur_seq_len += 1
                    m += 1
                seq_len = max(seq_len, cur_seq_len)

        return seq_len