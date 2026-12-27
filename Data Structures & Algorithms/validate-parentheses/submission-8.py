class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        brackets = {'{':'}', '[':']', '(':')'}

        for ele in s:
            if ele in ['[', '{', '(']:
                stack.append(ele)
            elif ele in [']', '}', ')'] and len(stack) != 0 and brackets[stack[-1]] == ele:
                stack.pop()
            else:
                return False
            
        if len(stack) == 0:
            return True
        return False