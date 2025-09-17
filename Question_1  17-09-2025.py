class Solution(object):
    def longestConsecutive(self, nums):
        current_streak = 0
        result = 0
        num_set = set(nums)
        for num in num_set:
            if num - 1 not in num_set:
                current_num = num
                current_streak = 1
                while current_num + 1 in num_set:
                    current_streak += 1
                    current_num += 1
                result = max(current_streak, result)
        return result


obj = Solution()
v = obj.longestConsecutive([100, 4, 4, 200, 1, 3, 2])
print(v)
