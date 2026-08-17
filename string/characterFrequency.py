string=input("enter the string")
frequency={}
for i in string:
  if i in frequency:
    frequency[i]+=1
  else:
    frequency[i]=1
print(frequency)
for i in frequency:
  print(i,"=",frequency[i])