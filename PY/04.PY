
# CONDINTIONAL STATEMENTS

# 

# 

# age = 18

# if age >= 18:
#     print("You are and adult.")
# else:
#     print("You are minor.")

    
# BMI Calculator and Categorizer
# Formula: BMI = weight(kg) / height(m)^2

# Get input from user
weight = float(input("Enter your weight in kilograms: "))
height = float(input("Enter your height in meters: "))

# Calculate BMI using the formula
bmi = weight / (height ** 2)

# Display the calculated BMI rounded to 2 decimal places
print(f"\nYour BMI is: {bmi:.2f}")

# Categorize BMI using conditional statements (if-elif-else)
if bmi < 18.5:
    # If BMI is less than 18.5, person is underweight
    category = "Underweight"
elif bmi < 24.9:
    # If BMI is between 18.5 and 24.9, person has normal weight
    # This condition only runs if the previous condition was False
    category = "Normal weight"
elif bmi < 29.9:
    # If BMI is between 24.9 and 29.9, person is overweight
    category = "Overweight"
else:
    # If BMI is 30.0 or above, person has obesity
    # This runs when all above conditions are False
    category = "Obesity"

# Display the BMI category
print(f"Category: {category}")


# **How the code works:**

# 1. **Input**: Takes weight (kg) and height (m) from the user
# 2. **Calculation**: Computes BMI using the formula weight/height²
# 3. **Conditional Logic**: 
#    - Checks conditions from lowest to highest BMI range
#    - Uses `elif` so only one category is assigned
#    - The `else` handles BMI ≥ 30.0
# 4. **Output**: Displays both the BMI value and category

# **Sample Output:**
# ```
# Enter your weight in kilograms: 70
# Enter your height in meters: 1.75

# Your BMI is: 22.86
# Category: Normal weight