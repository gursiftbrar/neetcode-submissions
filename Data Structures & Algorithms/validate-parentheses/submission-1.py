class Solution:
    def isValid(self, s: str) -> bool:
        
        stack = []

        pairs = {
            ")" : "(",
            "}" : "{",
            "]" : "["
        }

        opening = "(", "[", "{"
        closing = ")", "]", "}"

        for bracket in s:

            if bracket in opening:
                stack.append(bracket)

            elif bracket in closing:
                if not stack:
                    return False

                if stack[-1] == pairs[bracket]:
                    stack.pop()

                else:
                    return False
        return not stack


            