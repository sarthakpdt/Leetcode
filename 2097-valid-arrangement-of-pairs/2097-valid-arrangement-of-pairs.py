from collections import defaultdict
class Solution(object):
    def validArrangement(self, pairs):
        """
        :type pairs: List[List[int]]
        :rtype: List[List[int]]
        """
        graph=defaultdict(list)
        ind=defaultdict(int)
        outd=defaultdict(int)
        for u,v in pairs:
            graph[u].append(v)
            outd[u]+=1
            ind[v]+=1
        start=pairs[0][0]
        for node in outd:
            if (outd[node]-ind[node]==1):
                start=node
                break
        stack=[start]
        path=[]
        while (stack):
            node=stack[-1]
            if (graph[node]):
                nextn=graph[node].pop()
                stack.append(nextn)
            else:
                path.append(stack.pop())
        path.reverse()
        ans=[]
        for i in range(len(path)-1):
            ans.append([path[i],path[i+1]])
        return ans
        