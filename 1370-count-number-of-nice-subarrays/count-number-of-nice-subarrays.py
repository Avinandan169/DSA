class Solution(object):
    def numberOfSubarrays(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        #Avinandan169
        def atMost(goal):
            if goal<0:
                return 0
            l=0
            r=0
            n=len(nums)
            count=0
            n_o=0
            while r<n:
                n_o+=nums[r]%2
                while n_o>goal:
                    n_o-=nums[l]%2
                    l+=1
                count+=r-l+1
                r+=1
            return count

        return atMost(k)-atMost(k-1)