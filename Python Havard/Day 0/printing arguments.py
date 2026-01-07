# copilot: disable/enable
# Playing with print functions and built in functions
'''print("Hello, \"you\"")
name=input("Enter your name:")
# Remove white spaces from my input
name=name.strip()
# Capitalizing users name input
#name=name.capitalize()
name=name.title()
print(f"Hello, {name}")'''


#compiling the above codes in just One line
name=input("Enter Your Name").title().strip()
# Split the name into two halves
first , last =name.split(" ")
print(f"Hello {first}")
