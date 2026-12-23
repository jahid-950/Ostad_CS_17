# 6) Calculate basic salary, allowances, deductions, and net salary using functions.

# Basic salary is 50% of gross salary
def basic(s):
    return int(s * .5)
# medical and house allowances is 25% + 25% of gross salary
def allowances(s):
    return int(s * .25)

# tax deductions is 0.1% of gross salary
def deductions(s):
    return int(s * 0.01)
def net(s):
    return int(s - deductions(s))

sl = int(input("Enter your gross salary: "))

print(f"\n Basic salary: {basic(sl)}\n Medical allowance: {allowances(sl)}")
print(f"\n House allowance: {allowances(sl)}\n")
print(f"Tax deductions: {deductions(sl)} \n Net Salary: {net(sl)}\n")

