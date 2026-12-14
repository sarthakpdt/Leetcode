class Solution(object):
    def memLeak(self, memory1, memory2):
        i=1
        while max(memory1,memory2)>=i:
            if memory1>=memory2:
                memory1-=i
            else:
                memory2-=i
            i+=1
        return [i,memory1,memory2]