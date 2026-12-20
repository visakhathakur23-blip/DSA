###350. Intersection of Two Arrays II
#  Given two integer arrays nums1 and nums2,
#  return an array of their intersection. 
# Each element in the result must appear
#  as many times as it shows in both arrays
#  and you may return the result in any order.


class Solution:
    def intersection(self,num1:list[int],nums2:list[int])->list[int]:

        ans=[]

        for nums in num1:
            if nums in nums2:
                ans.append(nums)
                nums2.remove(nums)
        return (ans)


num1=list(map(int,input("Enter no 1: ").split()))
nums2=list(map(int,input("Enter no 2: ").split()))
obj=Solution()
result=obj.intersection(num1,nums2)
print(result)