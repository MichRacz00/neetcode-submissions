class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []

        for a in asteroids:
            survives = True
            if a < 0:
                while stack and stack[-1] > 0:
                    if abs(a) > abs(stack[-1]):
                        stack.pop()
                    elif abs(a) == abs(stack[-1]):
                        stack.pop()
                        survives = False
                        break
                    else:
                        survives = False
                        break
            
            if survives:
                stack.append(a)
        
        return stack
