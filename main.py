import csv
#initialize variables
orders_list = []
total = 0

#open and read file append to the orders list
with open("online_orders.csv", mode="r") as file:
    reader1 = csv.reader(file)
    for row in reader1:
        orders_list.append(row)
orders_list[0].append("total")

#take the quantity and unit price and multiply and add to thhe end of each order
for i in range(1, len(orders_list)):
    total = float(orders_list[i][4]) * float(orders_list[i][5])
    orders_list[i].append(total)

#print all orders to a new csv with the totals
with open("orders_total.csv", "w") as file2:
    writer = csv.writer(file2)
    for line in orders_list:
        writer.writerow(line)