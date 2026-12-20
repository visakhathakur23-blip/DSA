####167. Two Sum II - Input Array Is Sorted
# You are given a 1-indexed array of integers numbers that is already sorted in non-decreasing order.
# Find two numbers such that they add up to a specific target number. Let these two numbers be numbers[index1] and numbers[index2] where 1 <= index1 < index2 <= numbers.length.
# Return the indices of the two numbers index1 and index2 as an integer array [index1, index2] of length 2.
# The tests are generated such that there is exactly one solution. You may not use the same element twice.
# Your solution must use only constant extra space.


class Solution:
    def twosum(self,nums:list[int],target:int)->list[int]:
        left=0
        right=len(nums)-1

        while left<right:
            sum1=nums[left]+nums[right]
            if sum1==target:
                return(left+1,right+1)
            elif sum1>target:
                right-=1
            else :
                left +=1

nums=list(map(int,input("Enter array of integers num : ").split()))
target=int(input("Enter target : "))
obj=Solution()
result=obj.twosum(nums,target)
print(result)



class solution:
    def twosum(self,nums:list[int],target:int)->list[int]:
        n=len(nums)
        dict1={}

        for i in range(n):
            rem=target-nums[i]
            if rem in dict1:
                return[dict1[rem]+1,i+1]
            dict1[nums[i]]=i


nums=list(map(int,input("Enter array of integers num : ").split()))
target=int(input("Enter target : "))
obj=solution()
result=obj.twosum(nums,target)
print(result)