# 1. addition
def addition(first, second):
    return first + second

a = float(input("Enter the first number >>> "))
b = float(input("Enter the second number >>> "))
result = addition(a, b)
print(f"Result of summation: {result:.2f}")


# 2. division
def divide(a, b):
    return a / b

a = float(input("Enter the first number >>> "))
b = float(input("Enter the second number >>> "))
result = divide(a, b)
print(f"Result of division: {result:.2f}")


# 3. advanced
"""
hours = 330, wage = 86.1, bonus = 12%, tax = 35%, insurance = 4.5%, pension = 8%, ed_fund = 3%
1. gross = hours * wage
2. bonus_money = gross * bonus / 100
3. gross_after_bonus = gross + bonus_money
4. total_deduction = tax + insurance + pension + ed_fund
5. deduction_money = gross * total_deductions / 100
6. net_salary = gross - deduction_money
7. return net_salary
"""

def calculate_salary(hours, wage, bonus, tax, insurance, pension, ed_fund):
    gross = hours * wage
    print(f"\nGross before bonus: {gross:.2f} nis")

    bonus_money = gross * bonus / 100
    print(f"Bonus amount: {bonus_money:.2f} nis")

    gross_after_bonus = gross + bonus_money
    print(f"Gross after bonus: {gross:.2f} nis")

    total_deduction = tax + insurance + pension + ed_fund
    deduction_money = gross * total_deduction / 100
    print(f"Total deductions ({total_deduction:.2f}%): {deduction_money:.2f} nis")

    net_salary = gross - deduction_money
    return net_salary

a1 = float(input("Enter hours worked >>> "))
a2 = float(input("Enter wage per hour >>> "))
a3 = float(input("Enter bonus (%) >>> "))
a4 = float(input("Enter tax (%) >>> "))
a5 = float(input("Enter insurance (%) >>> "))
a6 = float(input("Enter pension (%) >>> "))
a7 = float(input("Enter education fund (%) >>> "))

result = calculate_salary(a1, a2, a3, a4, a5, a6, a7)
print(f"Net salary: {result:.2f} nis")
