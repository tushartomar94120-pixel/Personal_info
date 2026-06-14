# Name: Tushar Tomar
# Project: Personal Information Manager
# This program stores personal information, gets user input,
# validates input, and displays the information in a formatted way.

# Welcome message
print("=" * 50)
print("   WELCOME TO THE PERSONAL INFORMATION MANAGER")
print("=" * 50)
print()

# Static personal information
# Store name as a string
name = "Tushar Tomar"

# Store age as an integer
age = 24

# Store city as a string
city = "Baraut"

# Store hobby as a string
hobby = "Programming"

# Get user input
print("Please tell me about yourself:")
print("-" * 30)


# Get user's favorite food with validation
favorite_food = input("Enter your favorite food: ").strip()

while favorite_food == "":
    print("Favorite food cannot be empty. Please try again.")
    favorite_food = input("Enter your favorite food: ").strip()

# Get user's favorite color with validation
favorite_color = input("Enter your favorite color: ").strip()

while favorite_color == "":
    print("Favorite color cannot be empty. Please try again.")
    favorite_color = input("Enter your favorite color: ").strip()

# Format inputs using string methods
favorite_food = favorite_food.title()
favorite_color = favorite_color.title()

# Calculate age in months
age_in_months = age * 12

# Display formatted information
print("\n" + "=" * 50)
print("               PERSONAL INFORMATION")
print("=" * 50)
print()

print(f"Name           : {name.title()}")
print(f"Age            : {age} years ({age_in_months} months old)")
print(f"City           : {city.title()}")
print(f"Hobby          : {hobby.title()}")
print()
print(f"Favorite Food  : {favorite_food}")
print(f"Favorite Color : {favorite_color}")

print("=" * 50)
# Goodbye message
print("Thanks for using this program!")
print("Goodbye!")
print("=" * 50)