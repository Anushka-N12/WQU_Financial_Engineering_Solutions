# Calculate rate given present value, future value, and number of periods

def calculate_rate(present_value, future_value, periods):
    """
    r = (FV / PV)^(1/n) - 1
    where:
    PV = Present Value
    FV = Future Value
    n = number of periods
    """
    rate = (future_value / present_value) ** (1 / periods) - 1
    return rate

# Example usage
pv_amount = 1000
fv_amount = 1216.65 
periods = 3

rate_calculated = calculate_rate(pv_amount, fv_amount, periods)
print("Calculated Rate:", rate_calculated)