str=input("enter the string")
newstr=""
for i in str:
  newstr=i+newstr
print(newstr)
if str==newstr:
  print("palindrome")
else:
  print("not palindrome")

# using two pointer
string = "madam"

left = 0
right = len(string) - 1

is_palindrome = True

while left < right:
    if string[left] != string[right]:
        is_palindrome = False
        break

    left += 1
    right -= 1

if is_palindrome:
    print("Palindrome")
else:
    print("Not Palindrome")