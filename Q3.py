def calc_tax(*salary):
    try:
        per_month_tax = list(map(lambda x: x * 0.1, salary))
        return per_month_tax
    except TypeError:
        print("Use only integers or floats.")
    except Exception as message:
        print("Error!!!:", message)
n = int(input("no of members:"))
salaries = []
for i in range(n):
    per_mem_sal = int(input("salary:"))
    salaries.append(per_mem_sal)
salary= calc_tax(*salaries)
print(salary)