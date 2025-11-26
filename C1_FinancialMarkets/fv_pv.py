# Future Value and Present Value calculations

# Considering simple interest

# def future_value_simple(present_value, rate, time):
#     """
#     FV = PV + (PV * r * t)
#     where:
#     PV = Present Value
#     r = interest rate (as a decimal)
#     t = time period
#     """
#     fv = present_value + (present_value * rate * time)
#     return fv

# def present_value_simple(future_value, rate, time):
#     """
#     PV = FV / (1 + r * t)
#     where:
#     FV = Future Value
#     r = interest rate (as a decimal)
#     t = time period
#     """
#     pv = future_value / (1 + rate * time)
#     return pv

# # Example usage
# pv_amount = 1000
# rate = 0.05        
# time = 3          
# fv_amount = future_value_simple(pv_amount, rate, time)
# print("Future Value (Simple Interest):", fv_amount)

# fv_amount = 1150  
# rate = 0.05        
# time = 3          
# pv_calculated = present_value_simple(fv_amount, rate, time)
# print("Present Value (Simple Interest):", pv_calculated)

# Considering compound interest

def future_value(present_value, rate, periods):
    """
    FV = PV * (1 + r)^n
    where:
    PV = Present Value
    r = interest rate (as a decimal)
    n = number of periods
    """
    fv = present_value * (1 + rate) ** periods
    return fv

def present_value(future_value, rate, periods):
    """
    PV = FV / (1 + r)^n
    where:
    FV = Future Value
    r = interest rate (as a decimal)
    n = number of periods
    """
    pv = future_value / (1 + rate) ** periods
    return pv

# Example usage
pv_amount = 1000    
rate = 0.05        
periods = 10       

fv_amount = future_value(pv_amount, rate, periods)
print("Future Value:", fv_amount)

fv_amount = 1628.89  
rate = 0.05        
periods = 10       

pv_calculated = present_value(fv_amount, rate, periods)
print("Present Value:", pv_calculated)