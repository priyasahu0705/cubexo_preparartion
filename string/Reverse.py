string=input("enter the string")
"""
newStr=""
for i in string:
  newStr=i+newStr
print(newStr)

"""

result=""
i=len(string)-1
while i>=0:
  result+=string[i]
  i-=1
print(result)
