class Solution(object):
    def friendRequests(self,n,restrictions,requests):
        parent=list(range(n))
        rank=[0]*n
        def find(x):
            if (parent[x]!=x):
                parent[x]=find(parent[x])
            return parent[x]
        def union(a,b):
            x=find(a)
            y=find(b)
            if (rank[x]<rank[y]):
                parent[x]=y
            elif (rank[x]>rank[y]):
                parent[y]=x
            else:
                parent[y]=x
                rank[x]+=1
        ans=[]
        for u,v in requests:
            a=find(u)
            b=find(v)
            if (a==b):
                ans.append(True)
                continue
            flag=True
            for x,y in restrictions:
                p=find(x)
                q=find(y)
                if ((p==a and q==b) or (p==b and q==a)):
                    flag=False
                    break
            if (flag):
                union(a,b)
                ans.append(True)
            else:
                ans.append(False)
        return ans