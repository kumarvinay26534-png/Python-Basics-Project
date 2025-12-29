# Python-Basics-Project
#A collection of my first Python scripts and a Tip Calculator.
a = float(input("your subtotal: "))
tip_percentage = float(input("Enter a tip percentage: "))

tax = a * 0.08
# Fix: Use underscores here
tip_amount = (a * (tip_percentage / 100))
total = (a + tax + tip_amount)

print(f"Subtotal: ${a:.2f}")
print(f"Tax (8%): ${tax:.2f}")
print(f"Tip:      ${tip_amount:.2f}")
print(f"Total:    ${total:.2f}")
