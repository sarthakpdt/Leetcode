class Solution(object):
    def escapeGhosts(self,ghosts,target):
        tx,ty=target
        d=abs(tx)+abs(ty)
        return all(abs(x-tx)+abs(y-ty)>d for x,y in ghosts)