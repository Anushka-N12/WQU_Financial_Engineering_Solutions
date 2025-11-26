# Interest calc

p_amount = 1000
rate = 5.5
time = 3

# Simple interest
simple_interest = (p_amount * rate * time) / 100
print("Simple Interest:", simple_interest)

# Compound interest
compound_interest = p_amount * (1 + rate / 100) ** time - p_amount
print("Compound Interest:", compound_interest)