class Solution:
    def maxArea(self, height: List[int]) -> int:

        # Store the maximum water area found so far.
        # This is just one variable.
        res = 0

        # Start with two pointers:
        # l = leftmost line
        # r = rightmost line
        l, r = 0, len(height) - 1

        # Continue until the two pointers meet.
        while l < r:

            # Calculate the area between the two lines.
            # Width = r - l
            # Height = whichever line is shorter.
            area = (r - l) * min(height[l], height[r])

            # Update the maximum area if we found a bigger one.
            res = max(res, area)

            # If the left line is shorter, move left pointer.
            if height[l] < height[r]:
                l += 1

            # Otherwise, move the right pointer.
            else:
                r -= 1

        # Return the maximum area found.
        return res