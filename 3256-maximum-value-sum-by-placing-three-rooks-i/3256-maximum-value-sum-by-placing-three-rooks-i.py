class Solution(object):
    def maximumValueSum(self, board):
        top=[sorted([(v,j) for j,v in enumerate(row)], reverse=True)[:3] for row in board]
        m=len(board)
        ans=float('-inf')
        for i in range(m):
            for j in range(i+1, m):
                for k in range(j+1, m):
                    for v1,c1 in top[i]:
                        for v2,c2 in top[j]:
                            if c1==c2: continue
                            for v3,c3 in top[k]:
                                if c3!=c1 and c3!=c2:
                                    s=v1+v2+v3
                                    if s>ans: ans=s
        return ans