# 54. Spiral Matrix

# Given an m x n matrix, return all elements of the matrix in spiral order.


class Solution (object):
    def spiral(self,matrix:list[list[int]]) -> list[int]:

        n=len(matrix)
        m=len(matrix[0])

        total=n*m
        ans=[]
        c=0

        rowstart=0
        colstart=0
        rowend=n-1
        colend=m-1

        while c<total:
            for i in range (colstart,colend +1):
                ans.append(matrix[rowstart][i])
                c+=1
            rowstart+=1

            if c==total:
                break

            for i in range (rowstart,rowend +1):
                ans.append(matrix[i][colend])
                c+=1
            colend-=1

            if c==total:
                break

            for i in range (colend,colstart -1,-1):
                ans.append(matrix[rowend][i])
                c+=1
            rowend-=1

            if c==total:
                break

            for i in range (rowend,rowstart -1,-1):
                ans.append([i][colend])
                c+=1
            colend+=1

            if c==total:
                break

        return ans





n=int(input("Enter no.of rows : "))

matrix=[]

for i in range (n):
      row = list(map(int, input().split()))
      matrix.append(row)

obj = Solution()
result = obj.spiral(matrix)
print(result)