
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        res = []  
        # Stores all unique triplets whose sum is zero.
        # Space: O(k), where k is the number of returned triplets.

        nums.sort()
        # Sort the array so we can use the Two Pointers technique.
        # Time: O(n log n).
        # Python sorting can use O(n) temporary space.

        for i, a in enumerate(nums):
            # Outer loop: fix one number (a).
            # Runs up to n times.
            # Time: O(n).

            if i > 0 and a == nums[i - 1]:
                continue
            # Skip duplicate fixed numbers.
            # This prevents generating duplicate triplets.

            l, r = i + 1, len(nums) - 1
            # Left pointer starts just after a.
            # Right pointer starts at the last element.

            while l < r:
                # Move two pointers towards each other.
                # For each fixed number, this loop takes O(n) time.

                threeSum = a + nums[l] + nums[r]
                # Calculate the sum of our three selected numbers.

                if threeSum > 0:
                    r -= 1
                    # Sum is too large.
                    # Move right pointer left to get a smaller number.

                elif threeSum < 0:
                    l += 1
                    # Sum is too small.
                    # Move left pointer right to get a larger number.

                else:
                    # Sum is exactly zero: we found a valid triplet!

                    res.append([a, nums[l], nums[r]])
                    # Save the triplet in our result list.

                    l += 1
                    # Move left pointer forward to search for another triplet.

                    while l < r and nums[l] == nums[l - 1]:
                        l += 1
                    # Skip duplicate left values to avoid duplicate triplets.

        return res
        # Return all unique triplets.


# ==========================================
# TIME COMPLEXITY: O(n^2)
# ==========================================
# 1. Sorting: O(n log n).
# 2. Outer for loop: O(n).
# 3. Inner while loop: O(n) for each outer iteration.
# 4. Total: O(n * n) = O(n^2).
#
# O(n^2) dominates O(n log n).


# ==========================================
# SPACE COMPLEXITY
# ==========================================
# Auxiliary algorithm space: O(1), excluding output
# and sorting implementation overhead.
#
# Python's nums.sort() can use O(n) temporary space.
# The result list requires O(k) space, where k is
# the number of unique triplets returned.
#
# Therefore, strict Python implementation space,
# excluding output: O(n) worst case.
