class Solution(object):
    def largestRectangleArea(self, heights):
        """
        :type heights: List[int]
        :rtype: int
        """
        stack = []  # Stores indices of bars in increasing height order
        max_area = 0
        
        # Append a 0 height at the end to force remaining bars in the stack to pop
        for i, h in enumerate(heights + [0]):
            # When current bar is shorter than the bar at stack top, 
            # we've found the right boundary for the bar at stack top.
            while stack and heights[stack[-1]] > h:
                height = heights[stack.pop()]
                # Left boundary is the new stack top (or -1 if stack is empty)
                width = i if not stack else i - stack[-1] - 1
                max_area = max(max_area, height * width)
            
            stack.append(i)
            
        return max_area