# 1. The Template
letter = '''  
Dear <|Name|>, 
You are selected! 
<|Date|> 
'''

# 2. Get the data from the user
user_name = input("Enter Name: ")
current_date = input("Enter Date: ")

# 3. The "Find and Replace" Mechanism
# We replace the placeholders with the actual variables
letter = letter.replace("<|Name|>", user_name)
letter = letter.replace("<|Date|>", current_date)

# 4. Output the final result
print(letter)