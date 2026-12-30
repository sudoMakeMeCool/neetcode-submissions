class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for ele in tokens:
            if ele in ['+', '-', '*', '/']:
                a = stack.pop()
                b = stack.pop()
                if ele == '+':
                    stack.append(b + a)
                elif ele == '-':
                    stack.append(b - a)
                elif ele == '*':
                    stack.append(b * a)
                elif ele =='/':
                    stack.append(int(b / a))
            else:
                stack.append(int(ele))
        
        return stack[-1]