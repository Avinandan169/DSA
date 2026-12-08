class Solution(object):
    def subarraysWithKDistinct(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        #Avinandan169

        def Atmost(k):
            if k<=0:
                return 0

            l=0;r=0
            cut=0
            diff=0
            dict_map={}

            while r<len(nums):
                dict_map[nums[r]]=dict_map.get(nums[r],0)+1
                diff=len(dict_map)
                while diff>k:
                    dict_map[nums[l]]-=1
                    if dict_map[nums[l]]==0:
                        del dict_map[nums[l]]
                    diff=len(dict_map)
                    l+=1
                cut+= r-l+1
                r+=1
            return cut
        
        return Atmost(k)-Atmost(k-1)


