# 912. Sort an Array
# Given an array of integers nums, 
# sort the array in ascending order and return it.

# You must solve the problem without using any built-in functions 
# in O(nlog(n)) time complexity and with the smallest space complexity possible.

#inbuilt
# class Solution:
#     def array(self,nums:list[int])->list[int]:
#         nums.sort()
#         return nums



# nums=list(map(int,input("Enter array of intergers nums: ").split()))
# obj=Solution()
# result=obj.array(nums)
# print(result)


#Bubble sort
class Solution:
    def array(self,nums:list[int])->list[int]:
        n=len(nums)

        for i in range(n):
            isSwap=False
            for j in range(n-i-1):
                if nums[j]>nums[j+1]:
                    temp=nums[j]
                    nums[j]=nums[j+1]
                    nums[j+1]=temp
                    isSwap=False
            if not isSwap:
                break
        return nums

nums=list(map(int,input("Enter array of intergers nums: ").split()))
obj=Solution()
result=obj.array(nums)
print(result)
