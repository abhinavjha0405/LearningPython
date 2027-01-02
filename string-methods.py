#concatenation

text= "Hey Google"

print(text.lower())   #hey google
print(text.upper())   #HEY GOOGLE
print(text.title())   #Hey Google
print(text.swapcase())    #hEY gOOGLE
print(text.capitalize()) #Hey google


#cleaning data

messy = "   Hey Google   "
print(messy.strip())  #Hey Google
print(messy.lstrip())  #Hey Google    
print(messy.rstrip())  #       Hey Google


#Finding and Replacing
message = "I love Python programming with Python"

# Check if something exists
print("Python" in message)        # True
print(message.startswith("I"))   # True
print(message.endswith("Python")) # True

# Find position
print(message.find("Python"))     # 7 (first occurrence)
print(message.count("Python"))    # 2 (number of times)

# Replace
new_message = message.replace("Python", "JavaScript")
print(new_message)  # "I love JavaScript programming with JavaScript"