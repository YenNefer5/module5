import json
import csv
from collections import defaultdict
from datetime import datetime


with open('students.json', 'r', encoding="utf8") as file:
    data = json.load(file)

students_count = len(data)

oldest_student = max(data, key=lambda x: x['возраст'])

python_students_count = sum(1 for student in data if 'Python' in student['предметы'])


print(f'Общее количество студентов: {students_count}')
print(f'Самый старший студент: {oldest_student['имя']}, возраст: {oldest_student['возраст']}, город: {oldest_student['город']}')
print(f'Количество студентов, изучающих Python: {python_students_count}')



with open('sales.csv', 'r', encoding='utf-8') as file:
    reader = csv.DictReader(file)
    reader.fieldnames = [field.strip() for field in reader.fieldnames]
    sales = list(reader)

total_sales = sum(float(sale['Сумма']) for sale in sales)

product_sales = defaultdict(float)
for sale in sales:
    product_sales[sale['Продукт']] += float(sale['Сумма'])
top_product = max(product_sales, key=product_sales.get)

monthly_sales = defaultdict(float)
for sale in sales:
    date_str = sale['Дата']
    date_obj = datetime.strptime(date_str, '%Y-%m-%d')
    month_str = date_obj.strftime('%Y-%m')
    monthly_sales[month_str] += float(sale['Сумма'])

print(f"Общая сумма продаж за весь период: {total_sales}")
print(f"Продукт с самым высоким объемом продаж: {top_product}")
print("Общая сумма продаж по месяцам:")
for month, sum_amount in sorted(monthly_sales.items()):
    print(f"{month}: {sum_amount}")



with open('employees.json', 'r', encoding="utf8") as employ:
    employees = json.load(employ)

with open('performance.csv', 'r', encoding='utf-8') as f_csv:
    read = csv.DictReader(f_csv)
    performance_data = list(read)

employees_dict = {emp['id']: emp for emp in employees}

performance_values = []
max_performance = None
best_employee = None

for perf in performance_data:
    emp_id = int(perf['employee_id'])
    performance_score = float(perf['performance'])
    employee_info = employees_dict.get(emp_id)
    if employee_info:
        performance_values.append(performance_score)
        if  (max_performance is None) or (performance_score > max_performance):
            max_performance = performance_score
            best_employee = employee_info

average_performance = sum(performance_values) / len(performance_values) if performance_values else 0

print(f"Средняя производительность: {average_performance:.2f}")
if best_employee:
    print(f"Лучший сотрудник: {best_employee['имя']}")
    print(f"Показатель производительности: {max_performance}")