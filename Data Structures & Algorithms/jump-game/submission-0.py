class Solution:
    def canJump(self, nums: List[int]) -> bool:
        # nums = [1,2,0,1,0]
        # True

        # nums = [1,2,1,0,1]
        # False

        goal = len(nums) - 1
        for i in range(len(nums) - 1, -1, -1):
            # goal reachable if i + nums[i] = goal
            if i + nums[i] >= goal:
                goal = i

            # nums = [6,2,1,0,1]
            #                 g
            #
        return goal == 0
