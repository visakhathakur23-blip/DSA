# 1108. Defanging an IP Address

# Given a valid (IPv4) IP address, return a defanged version of that IP address.

# A defanged IP address replaces every period "." with "[.]".


# class solution (object):
#     def defangip(self,address:str) -> str:

#         ans=""

#         for i in address:
#             if i!=".":
#                 ans+=i

#             else:
#                 ans+="[.]"
#         return ans

# address=(input("Enter valid ip address: "))
# obj=solution()
# result=obj.defangip(address)
# print(result)


class solution (object):
    def defangip(self,address:str) -> str:
        return address.replace(".","[.]")

address=(input("Enter valid ip address: "))
obj=solution()
result=obj.defangip(address)
print(result)

