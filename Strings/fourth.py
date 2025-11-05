##define two strings
string1="Hello"
string2="World"
##concatenate the strings
result= string1 + " " + string2
##Print the result
print("Concatenated Strings:",result)
##Get the length of the string
length = len(result)
print("Length of the String:", length)
##Access individual characters by index
first_char=result[0]
last_char=result[-1]
print("First Character:", first_char)
print("Last Character:",last_char)
##Check if a substring exists in the string
substring="lo"
if substring in result:
    print(f"'{substring}'is not present in the string.")
##Convert the string to uppercase and lowercase
uppercase_result=result.upper()
lowercase_result=result.lower()
print("Uppercase:", uppercase_result)
print("Lowercase:", lowercase_result)
      
