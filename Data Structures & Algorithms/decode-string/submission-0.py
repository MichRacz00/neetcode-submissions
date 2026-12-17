class Solution:
    def decodeString(self, s: str) -> str:
        stack = [] # (cur_multiplier, prev_context)

        multiplier = 0
        string = ""
        for c in s:
            if c.isalpha():
                string += c

            elif c.isnumeric():
                multiplier = multiplier * 10 + int(c)

            elif c == '[':
                stack.append((multiplier, string))
                multiplier = 0
                string = ""

            elif c == ']':
                cur_multiplier, prev_context = stack.pop()
                prev_context += string * cur_multiplier
                string = prev_context
        
        return string