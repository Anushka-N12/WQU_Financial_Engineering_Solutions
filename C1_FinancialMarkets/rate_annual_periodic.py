# Calculate annual rate given periodic rate and number of periods & vice versa

# Function to calculate annual rate from periodic rate
def calculate_annual_rate(periodic_rate, periods_per_year):
    """
    Annual Rate = (1 + periodic_rate)^(periods_per_year) - 1
    where:
    periodic_rate = interest rate per period (as a decimal)
    periods_per_year = number of compounding periods in a year
    """
    annual_rate = (1 + periodic_rate) ** periods_per_year - 1
    return annual_rate

# Example usage
periodic_rate = 0.01  # 1% periodic rate
periods_per_year = 12  # Monthly compounding

# annual_rate_calculated = calculate_annual_rate(periodic_rate, periods_per_year)
# print("Calculated Annual Rate:", annual_rate_calculated)

# # Function to calculate periodic rate from annual rate
# def calculate_periodic_rate(annual_rate, periods_per_year):
#     """
#     Periodic Rate = (1 + annual_rate)^(1/periods_per_year) - 1
#     where:
#     annual_rate = interest rate per year (as a decimal)
#     periods_per_year = number of compounding periods in a year
#     """
#     periodic_rate = (1 + annual_rate) ** (1 / periods_per_year) - 1
#     return periodic_rate

# # Example usage
# annual_rate = 0.12  # 12% annual rate
# periods_per_year = 12  # Monthly compounding

# periodic_rate_calculated = calculate_periodic_rate(annual_rate, periods_per_year)
# print("Calculated Periodic Rate:", periodic_rate_calculated)