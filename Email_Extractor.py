import re

text = "Contact us at support@gmail.com or sales@yahoo.com. You can also write to admin@company.org.com, or visiting our website on https://pixabay.org.com or call us on +962779568412, Go to www.google.tesla.com"


emails = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z0-9.-]+\.?[a-zA-Z]{2,}", text)
print(emails)


http = re.findall(r"https?://[^\s]+", text)
print(http)


http = re.findall(r"www\.[^\s]+", text)
print(http)
 

http = re.findall(r"\+[0-9]{,14}", text)
print(http)


# With Email:
# a-z : any lowercase letter
# A-Z : any upper case letter
# 0-9 : any digit from 1 two 9
# _ : under score
# % : percent
# + : plus
# - : minus
# + in [a-zA-Z0-9_%+-]+ : means one or more of these characters
# @ : @
# \. : an actual period
# . : dot alone means any character
# {min, max} : means repeat the previous pattern form x to y times.

# With https:
# ? : means the character before is optional
# [] : character set
# [^] : carrot inside the list means not
# \s : whitespace (space, tab, newline)
# [^\s] : any character that is not a space
# []+ : one or more of that list