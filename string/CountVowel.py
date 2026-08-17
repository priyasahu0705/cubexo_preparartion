string="python developer"
vowel=0
consonant=0
check_vowel='aeiouAeiou'
for i in string:
  if i in check_vowel:
    vowel+=1
  elif (i >= 'a' and i <= 'z') or (i >= 'A' and i <= 'Z'):
        consonant += 1
print(vowel,consonant)