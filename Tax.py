loan_amount = float(input("Enter the loan amount: "))
interest_rate = float(input("Enter the interest rate (as a percentage): "))
# Calculate the interest amount
interest_amount = loan_amount * (interest_rate / 100)
# Calculate the total amount to be paid
total_amount = loan_amount + interest_amount
print(f"The interest amount is: {interest_amount}")
print(f"The total amount to be paid is: {total_amount}")

