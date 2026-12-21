class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        out = []
        nums.sort()
        n = len(nums)
        for i, num in enumerate(nums):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            target = 0 - num
            left, right = i + 1, n - 1
            while left < right:
                if nums[left] + nums[right] == target:
                    out.append([num, nums[left], nums[right]])
                elif nums[left] + nums[right] < target:
                    left += 1
                    continue
                elif nums[left] + nums[right] > target:
                    right -= 1
                    continue
                while left < right and nums[left] == nums[left + 1]:
                    left += 1
                left += 1
                while left < right and nums[right] == nums[right - 1]:
                    right -= 1
                right -= 1
        
        return out
            

            