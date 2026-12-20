# wap to know the frequency of element


list=["Abhinav","Aman","Jyoti","Abhinav","Yash","Aman","Jyoti","Yash","Aman","Yash"]

freq={}

for name in list:
    if name not in freq:
        freq[name]=1
    else:
        freq[name]+=1

print(freq)