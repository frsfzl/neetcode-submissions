class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        count = defaultdict(int)
        for ch in s1:
            count[ch] += 1
        l = 0
        count2 = defaultdict(int)
        for r in range(len(s2)):
            if r < len(s1):
                count2[s2[r]] += 1
                if count == count2:
                    return True
                continue
            count2[s2[r]] += 1
            count2[s2[l]] -= 1
            if count2[s2[l]] == 0:
                del count2[s2[l]]
            l += 1
            if count == count2:
                return True
            
        return False
            