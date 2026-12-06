class Solution(object):
    def numSubarraysWithSum(self, nums, goal):
        """
        :type nums: List[int]
        :type goal: int
        :rtype: int
        """
        def atMost(k):
            if k < 0:
                return 0
            
            l = 0
            curr_sum = 0
            count = 0
            
            for r in range(len(nums)):
                curr_sum += nums[r]
                
                while curr_sum > k:
                    curr_sum -= nums[l]
                    l += 1
                
                count += (r - l + 1)
                
            return count
            
        return atMost(goal) - atMost(goal - 1)