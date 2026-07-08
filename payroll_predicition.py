import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression

employees = []

num = 5

for i in range(num):

    print(f"\nEmployee {i+1}")

    name = input("Employee Name : ")
    exp = float(input("Experience : "))
    annual_salary = float(input("Annual Salary : "))
    pf_percent = float(input("PF % : "))
    esi_percent = float(input("ESI % : "))
    tax = float(input("Tax Amount : "))

    monthly_salary = annual_salary / 12

    pf = monthly_salary * pf_percent / 100

    esi = monthly_salary * esi_percent / 100

    net_salary = monthly_salary - pf - esi - tax

    employees.append([
        name,
        exp,
        annual_salary,
        monthly_salary,
        pf,
        esi,
        tax,
        net_salary
    ])

df = pd.DataFrame(
    employees,
    columns=[
        "Name",
        "Experience",
        "Annual Salary",
        "Monthly Salary",
        "PF",
        "ESI",
        "Tax",
        "Net Salary"
    ]
)

print("\nEmployee Payroll")

print(df)

salary = np.array(df["Net Salary"])

print("\nHighest Salary :", np.max(salary))

print("Lowest Salary :", np.min(salary))

print("Average Salary :", np.mean(salary))

X = df[["Experience"]]

y = df["Annual Salary"]

model = LinearRegression()

model.fit(X, y)

future_exp = float(input("\nPredict Salary for Experience : "))

prediction = model.predict([[future_exp]])

print("Predicted Annual Salary :", prediction[0])


