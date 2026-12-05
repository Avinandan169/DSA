class Solution(object):
    def isMatch(self, s, p):
        """
        :type s: str
        :type p: str
        :rtype: bool
        """
        #Avinandan169

        m=len(s)
        n=len(p)
        dp=[[False]*(n+1) for _ in range(m+1)]
        dp[0][0]=True

        for j in range(2,n+1):
            if p[j-1]=='*':
                dp[0][j]=dp[0][j-2]

        for i in range(1,m+1):
            sc=s[i-1]
            for j in range(1,n+1):
                pc=p[j-1]
                if pc=='*':
                    prev=p[j-2]
                    dp[i][j]=dp[i][j-2] or ((prev=='.' or prev==sc) and dp[i-1][j])
                elif pc=='.' or pc==sc:
                    dp[i][j]=dp[i-1][j-1]

        return dp[m][n]
        