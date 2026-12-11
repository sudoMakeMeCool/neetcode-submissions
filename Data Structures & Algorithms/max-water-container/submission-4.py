class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxa = 0
        n = len(heights)

        front = 0
        back = n - 1

        while front < back:
            area = (back - front) * min(heights[back], heights[front])
            if area > maxa:
                maxa = area
            
            if heights[front] < heights[back]:
                front += 1
            else:
                back -= 1

        return maxa