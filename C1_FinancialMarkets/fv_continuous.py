# Calculate future value with continuous compounding

from math import exp

def fv_continuous_compounding(principal, rate, time):
    """
    Calculate the future value of an investment with continuous compounding.

    Parameters:
    principal (float): The initial amount of money invested.
    rate (float): The annual interest rate (as a decimal).
    time (float): The time the money is invested for in years.

    Returns:
    float: The future value of the investment.
    """
    return principal * exp(rate * time)

# Example usage:
if __name__ == "__main__":    
    P = 1000  # principal amount
    r = 0.05  # annual interest rate (5%)
    t = 10    # time in years

    fv = fv_continuous_compounding(P, r, t)
    print(f"The future value of the investment is: ${fv:.2f}")