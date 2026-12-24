class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pairs = {"]": "[", "}": "{", ")": "("}
        for ch in s:
            if ch in "([{":
                stack.append(ch)
            if ch in "}])":
                if not stack or stack.pop() != pairs[ch]:
                    return False
        if not stack:
            return True
        return False