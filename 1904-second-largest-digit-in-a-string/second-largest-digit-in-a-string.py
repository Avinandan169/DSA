class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """
        #Avinandan169
        first=-1
        sec=-1
        for c in s:
            if c.isdigit():
                digit=int(c)
                if digit>first:
                    sec,first=first,digit
                elif sec<digit<first:
                    sec=digit
        return sec
