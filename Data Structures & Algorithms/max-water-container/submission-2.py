class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxa = 0

        front = 0
        back = len(heights) - 1

        while front < back:
            if (back - front) * min(heights[back], heights[front]) > maxa:
                maxa = (back - front) * min(heights[back], heights[front])
            if heights[front] < heights[back]:
                front += 1
            else:
                back -= 1

        return maxa
                