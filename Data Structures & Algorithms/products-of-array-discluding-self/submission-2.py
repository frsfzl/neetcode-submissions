class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        out = [[] for _ in range(n)]
        prefix = 1
        left = [1] * n
        for i in range(n):
            left[i] = prefix
            prefix *= nums[i]

        postfix = 1
        right = [1] * n
        for i in range(n-1,-1,-1):
            right[i] = postfix
            postfix *= nums[i]
        
        for i in range(n):
            out[i] = left[i] * right[i]
        
        return out