class Solution(object):
    def reversePairs(self, nums):
        def ms(l, r):
            if r - l <= 1:
                return 0
            m = (l + r) // 2
            cnt = ms(l, m) + ms(m, r)
            j = m
            for i in range(l, m):
                while j < r and nums[i] > 2 * nums[j]:
                    j += 1
                cnt += j - m
            nums[l:r] = sorted(nums[l:r])
            return cnt
        return ms(0, len(nums))