# decending order\


class Solution:
    def desecnding(self,nums:list[int])->list[int]:
        n=len(nums)

        for i in range(n):
            for j in range(n-i-1):
                if nums[j+1]>nums[j]:
                    temp=nums[j+1]
                    nums[j+1]=nums[j]
                    nums[j]=temp

        return nums

nums=list(map(int,input("Enter array of intergers nums: ").split()))
obj=Solution()
result=obj.desecnding(nums)
print(result)
