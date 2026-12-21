class Solution(object):
    def possiblyEquals(self,s1,s2):
        n=len(s1)
        m=len(s2)
        dp={}

        def solve(i,j,diff):
            if (i==n and j==m):
                return diff==0

            key=(i,j,diff)
            if (key in dp):
                return dp[key]

            if (i<n and s1[i].isdigit()):
                num=0
                for x in range(i,min(i+3,n)):
                    if (s1[x].isdigit()):
                        num=num*10+int(s1[x])
                        if (solve(x+1,j,diff+num)):
                            dp[key]=True
                            return True
                    else:
                        break

            if (j<m and s2[j].isdigit()):
                num=0
                for x in range(j,min(j+3,m)):
                    if (s2[x].isdigit()):
                        num=num*10+int(s2[x])
                        if (solve(i,x+1,diff-num)):
                            dp[key]=True
                            return True
                    else:
                        break

            if (diff>0 and j<m and s2[j].isalpha()):
                if (solve(i,j+1,diff-1)):
                    dp[key]=True
                    return True

            if (diff<0 and i<n and s1[i].isalpha()):
                if (solve(i+1,j,diff+1)):
                    dp[key]=True
                    return True

            if (diff==0 and i<n and j<m and s1[i].isalpha() and s2[j].isalpha() and s1[i]==s2[j]):
                if (solve(i+1,j+1,diff)):
                    dp[key]=True
                    return True

            dp[key]=False
            return False

        return solve(0,0,0)