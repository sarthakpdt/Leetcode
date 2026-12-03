class Solution(object):
    def sortItems(self,n,m,group,beforeItems):
        for i in range(n):
            if (group[i]==-1):
                group[i]=m
                m+=1
        itemGraph=[[] for i in range(n)]
        groupGraph=[[] for i in range(m)]
        itemIndegree=[0]*n
        groupIndegree=[0]*m
        for i in range(n):
            for j in beforeItems[i]:
                itemGraph[j].append(i)
                itemIndegree[i]+=1
                if (group[j]!=group[i]):
                    groupGraph[group[j]].append(group[i])
                    groupIndegree[group[i]]+=1
        def topo(graph,indegree,size):
            q=[]
            for i in range(size):
                if (indegree[i]==0):
                    q.append(i)
            ans=[]
            while (q):
                node=q.pop(0)
                ans.append(node)
                for child in graph[node]:
                    indegree[child]-=1
                    if (indegree[child]==0):
                        q.append(child)
            return ans
        groupOrder=topo(groupGraph,groupIndegree,m)
        if (len(groupOrder)!=m):
            return []
        itemOrder=topo(itemGraph,itemIndegree,n)
        if (len(itemOrder)!=n):
            return []
        groupItems=[[] for i in range(m)]
        for i in itemOrder:
            groupItems[group[i]].append(i)
        ans=[]
        for i in groupOrder:
            ans.extend(groupItems[i])
        return ans