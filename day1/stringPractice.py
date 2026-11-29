#string all methods

str ="Hello,WorlD"

# sUpper=str.upper()
# sLower=str.lower()
# print(sUpper) #convert string to upper case
# print(sLower)  #convert string to lower case
#sTitle = str.title()  #capitalized the 1st letter of a string
#print(sTitle)
# sCapitalize = str.Capitalize() ---doubt
# print(sCapitalize)

#strModify = str.strip()
#for ex: str ="####hello world"
#strModify = str.lstrip('#') # remove space or char from left side
#strModify = str.rstrip('#') # remove space or char from right side
#print(strModify) #remove space or char from both side



#sReplace=str.replace("world","friends") #replace function takes two parameter old and new
#print(sReplace)
sSplitString =str.split(',')  # split the string based on the parameter , note: default  parameter is space
print(sSplitString)

sJoin = ','.join(sSplitString)
#print(sJoin)

sFind =str.find('l')  #return the index
#print(sFind)

sCount =str.count('l') #return the count of a char
print(sCount)

sStartWith =str.startswith(('l'))  # return true false
print(sStartWith)

sEndWith =str.endswith(('d')) # return true false
print(sEndWith)

sSwapCase=str.swapcase()  #conert samll letter to caps and vise-versa
print(sSwapCase)











