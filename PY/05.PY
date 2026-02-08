# # LOOPS

# # LOOPS
# # For Loop: Known iteration
# # While Loop: Unknown iteration
# # Rule of Thumb:If you can count it use for loop,If you are waiting for a condition use while loop

# for i in range (5):
#     print(i)

# for i in range(1, 6):
#  print(i)

# for i in range(0, 10, 2):
#    print(i)

# count = 0
# while count < 5:
#    print(count)
#    count +=1

# Multiplication Table Generator
# This program creates a times table for any number you choose

# Ask the user which number's table they want to see
number = int(input("Enter a number for multiplication table: "))

# Ask how many lines of the table they want (like 1x5, 2x5, 3x5... up to what?)
limit = int(input("Enter how many multiples you want: "))

# Print a nice header to show what table we're creating
print(f"\nMultiplication Table for {number}:")
print("-" * 30)  # This prints a line of dashes to make it look neat

# Now we use a loop to create each line of the table
# The loop will run from 1 to the limit number
for i in range(1, limit + 1):
    # Calculate the result by multiplying our number with i
    result = number * i
    
    # Print each line in a nice format
    # For example: "5 x 1 = 5"
    print(f"{number} x {i} = {result}")


# HOW THIS WORKS:
# Imagine you're writing the 5 times table on paper
# You write: 5 x 1 = 5, then 5 x 2 = 10, then 5 x 3 = 15, and so on
# The loop does this automatically - it counts from 1 upwards
# and multiplies your number by each count, then shows the answer!1
   


