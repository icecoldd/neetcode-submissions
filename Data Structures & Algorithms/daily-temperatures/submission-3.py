class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        size = len(temperatures)
        stack = []
        result = [0] * size
        
        for i in range(size):
            if not stack:
                stack.append(i)
                continue
            if temperatures[stack[-1]] < temperatures[i]:
                while stack and temperatures[stack[-1]] < temperatures[i]:
                    day = stack.pop()
                    result[day] = i - day
            stack.append(i)

        return result