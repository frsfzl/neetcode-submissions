class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = defaultdict(int)
        longest = 0
        left = 0
        for right in range(len(s)):
            count[s[right]] += 1
            while max(count.values()) + k < right - left + 1:
                count[s[left]] -= 1
                left += 1
            longest = max(longest, right - left + 1)
        
        return longest