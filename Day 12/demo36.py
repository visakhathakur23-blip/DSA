###1 Two sum
# You are given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.
# You may assume that each input would have exactly one solution, and you may not use the same element twice.
# You can return the answer in any order.

class solution:
    def twosum(self,nums:list[int],target:int)->list[int]:
        n=len(nums)
        dict1={}

        for i in range(n):
            rem=target-nums[i]
            if rem in dict1:
                return[dict1[rem],i]
            dict1[nums[i]]=i


nums=list(map(int,input("Enter array of integers num : ").split()))
target=int(input("Enter target : "))
obj=solution()
result=obj.twosum(nums,target)
print(result)