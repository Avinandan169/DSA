class Solution(object):
    def checkString(self, s):
        """
        :type s: str
        :rtype: bool
        """
        counter=0

        for ch in s:
            if ch=='b':
                counter+=1
            if ch=='a' and counter>=1:
                return False 
        return True
            
        