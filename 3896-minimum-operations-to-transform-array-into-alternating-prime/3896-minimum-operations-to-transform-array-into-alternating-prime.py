class Solution(object):
    def minOperations(self,nums):
        mx=max(nums)+100
        is_prime=[True]*(mx+1)
        is_prime[0]=is_prime[1]=False
        for i in range(2,int(mx**0.5)+1):
            if is_prime[i]:
                is_prime[i*i:mx+1:i]=[False]*len(range(i*i,mx+1,i))
        ans=0
        for i,x in enumerate(nums):
            if i%2==0:
                while not is_prime[x]:
                    x+=1
                    ans+=1
            else:
                while is_prime[x]:
                    x+=1
                    ans+=1
        return ans