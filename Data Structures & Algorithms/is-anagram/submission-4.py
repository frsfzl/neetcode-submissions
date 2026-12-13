class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_count = {}
        for ch in s:
            s_count[ch] = s_count.get(ch, 0) + 1
        
        for ch in t:
            if ch not in s_count:
                return False
            s_count[ch] -= 1
        
        for key in s_count.keys():
            if s_count[key] != 0:
                return False
        
        return True