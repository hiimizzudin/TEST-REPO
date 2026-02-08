# # PRIME CHECKER with BOTH *args AND **kwargs
# # You can use both together!

# def ultimate_prime_checker(*numbers, **options):
#     """
#     Ultimate prime checker
#     *numbers = any amount of numbers to check
#     **options = named settings like verbose, format, etc.
#     """
    
#     # Get options
#     verbose = options.get('verbose', False)
#     output_format = options.get('format', 'simple')
    
#     results = {}
    
#     for num in numbers:
#         # Check if prime
#         if num <= 1:
#             is_prime = False
#         else:
#             is_prime = True
#             for divisor in range(2, num):
#                 if num % divisor == 0:
#                     is_prime = False
#                     break
        
#         results[num] = is_prime
        
#         # Display based on format
#         if output_format == 'detailed':
#             status = "PRIME ⭐" if is_prime else "NOT PRIME ✗"
#             print(f"Number {num}: {status}")
#         elif verbose:
#             print(f"{num} → {is_prime}")
    
#     return results


# # HOW TO USE BOTH *args AND **kwargs:
# print("\n\nULTIMATE PRIME CHECKER (*args + **kwargs):")
# print("-" * 50)

# # Pass multiple numbers AND named options!
# result1 = ultimate_prime_checker(2, 5, 7, 10, 13, format='detailed')
# print(f"\nResults: {result1}\n")

# result2 = ultimate_prime_checker(10,5, 20, verbose=True, format='simple')
# print(f"Results: {result2}")


# # COMBINING *args AND **kwargs:
# # Order matters: *args must come BEFORE **kwargs
# # def function(*args, **kwargs):  ✓ Correct
# # def function(**kwargs, *args):  ✗ Wrong!
# #
# # *args catches unnamed arguments (positional)
# # **kwargs catches named arguments (keyword)


# TEMPERATURE CONVERTERS using LAMBDA
# Quick one-line converter functions

print("\n\nTEMPERATURE CONVERTERS WITH LAMBDA:")
print("-" * 70)

# Lambda for Celsius to Fahrenheit
c_to_f = lambda c: (c * 9/5) + 32

# Lambda for Fahrenheit to Celsius
f_to_c = lambda f: (f - 32) * 5/9

# Lambda with multiple parameters (temp and unit)
convert_temp = lambda temp, unit: (temp * 9/5) + 32 if unit == 'C' else (temp - 32) * 5/9

# Test the lambda functions
print("Celsius to Fahrenheit:")
print(f"0°C = {c_to_f(0)}°F")
print(f"25°C = {c_to_f(25)}°F")
print(f"100°C = {c_to_f(100)}°F")

print("\nFahrenheit to Celsius:")
print(f"32°F = {f_to_c(32)}°C")
print(f"68°F = {f_to_c(68)}°F")
print(f"212°F = {f_to_c(212)}°F")

print("\nFlexible converter:")
print(f"37°C = {convert_temp(37, 'C')}°F")
print(f"98.6°F = {convert_temp(98.6, 'F')}°C")


# LAMBDA EXPLANATION:
# lambda parameters: expression
# 
# Regular function:     Lambda version:
# def c_to_f(c):        c_to_f = lambda c: (c * 9/5) + 32
#     return (c*9/5)+32
#
# Lambda is shorter but only for simple operations!