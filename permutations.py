
class Solution:
    def permute(self, nums):
        result = []
        path = []
        used = [False] * len(nums)

        def backtrack():
            if len(path) == len(nums):
                result.append(path[:])
                return

            for i in range(len(nums)):
                if not used[i]:
                    # Choose
                    path.append(nums[i])
                    used[i] = True

                    # Explore
                    backtrack()

                    # Backtrack
                    path.pop()
                    used[i] = False

        backtrack()
        return result
