# 1672. Richest Customer Wealth

# You are given an m x n integer grid accounts where
# accounts[i][j] is the amount of money the i​​​​​​​​​​​th​​​​ customer
# has in the j​​​​​​​​​​​th​​​​ bank.
# Return the wealth that the richest customer has.

# A customer's wealth is the amount of money they have
# in all their bank accounts. 
# The richest customer is the customer that has the maximum wealth.


class Solution (object):
    def wealth(self,accounts:list[list[int]]) -> int :
        ans=0

        for account in accounts:
            ans=max(ans,sum(account))

        return ans
    
n=int(input("number of customers: "))

accounts=[]

for i in range (n):
    account=list(map(int,input(f"Amount of money for customer {i+1}:").split()))
    accounts.append(account)
obj=Solution()
result=obj.wealth(accounts)
print(result)



