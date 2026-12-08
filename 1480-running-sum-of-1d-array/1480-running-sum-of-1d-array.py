class Solution(object):
    def runningSum(self, nums):
        n=len(nums)
        lst=[]
        sum=0
        for i in range(n):
            sum+=nums[i]
            lst.append(sum)
        return lst

        