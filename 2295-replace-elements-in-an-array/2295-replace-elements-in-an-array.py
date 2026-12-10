class Solution(object):
    def arrayChange(self,nums,operations):
        mp={}
        for i in range(len(nums)):
            mp[nums[i]]=i
        for i in range(len(operations)):
            old=operations[i][0]
            new=operations[i][1]
            index=mp[old]
            nums[index]=new
            mp[new]=index
            del mp[old]
        return nums