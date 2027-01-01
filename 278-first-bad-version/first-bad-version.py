# The isBadVersion API is already defined for you.
# @param version, an integer
# @return a bool
# def isBadVersion(version):

class Solution(object):
    def firstBadVersion(self, n):
        """
        :type n: int
        :rtype: int
        """
        #Avinandan169
        low=1
        high=n

        while low<high:
            mid=(high+low)//2
            if isBadVersion(mid):
                high=mid
            else:
                low=mid+1
        
        return low

            

        