import csv

total_cost = 0

with (open('prices.txt', 'r', encoding='utf-8') as txtfile):
    with open('prices.csv', 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = (['Наименование товара', 'Количество товара', 'Цена(в рублях) товара за 1 шт.'])
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for line in txtfile:
            line = line.strip()
            parts = line.split('\t')
            if len(parts) == 3:
                name = parts[0]
                quantity = int(parts[1])
                price = int(parts[2])
                item_total = quantity * price
                total_cost += item_total
                item = {
                    'Наименование товара': parts[0],
                    'Количество товара': parts[1],
                    'Цена(в рублях) товара за 1 шт.': parts[2]
                }
                writer.writerow(item)

print(f"Общая стоимость заказа: {total_cost} рублей")