class Solution(object):
    def pivotArray(self, nums, pivot):
        """
        :type nums: List[int]
        :type pivot: int
        :rtype: List[int]
        """
        #Avinandan169
        less=[]
        equal=[]
        greater=[]
        for x in nums:
            if x<pivot:
                less.append(x)
            elif x==pivot:
                equal.append(x)
            else:
                greater.append(x)
        return less+equal+greater
        