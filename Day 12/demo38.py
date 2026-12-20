# 349. Intersection of Two Arrays
# Given two integer arrays nums1 and nums2,
# return an array of their intersection. 
# Each element in the result must be unique 
# and you may return the result in any order.


# class Solution:
#     def intersection(self,num1:list[int],nums2:list[int])->list[int]:
#         set1=set(num1)
#         set2=set(nums2)

#         return list(set1&set2)

# num1=list(map(int,input("Enter no 1: ").split()))
# nums2=list(map(int,input("Enter no 2: ").split()))
# obj=Solution()
# result=obj.intersection(num1,nums2)
# print(result)


# class Solution:
#     def intersection(self,num1:list[int],nums2:list[int])->list[int]:
#         set1=set(num1)
#         set2=set(nums2)

#         return list(set1.intersection(set2))

# num1=list(map(int,input("Enter no 1: ").split()))
# nums2=list(map(int,input("Enter no 2: ").split()))
# obj=Solution()
# result=obj.intersection(num1,nums2)
# print(result)


class Solution:
    def intersection(self,num1:list[int],nums2:list[int])->list[int]:
        
        return list(set(num1)&set(nums2))

num1=list(map(int,input("Enter no 1: ").split()))
nums2=list(map(int,input("Enter no 2: ").split()))
obj=Solution()
result=obj.intersection(num1,nums2)
print(result)
