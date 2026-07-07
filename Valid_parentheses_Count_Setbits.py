class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        mapping = {')': '(', '}': '{', ']': '['}

        for ch in s:
            if ch in mapping.values(): # opening brackets
                stack.append(ch)
            elif ch in mapping: # closing brackets
                if not stack or stack[-1]!= mapping[ch]:
                    return False
                stack.pop()

        return len(stack) == 0

  class Solution:
    def setBits(self, n):
        count = 0
        while n:
            n = n & (n - 1) # removes the rightmost set bit
            count += 1
        return count
