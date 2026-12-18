import numpy as np

# Generate random monthly sales data for 4 products across 5 months (shape: 4x5)
sales = np.random.randint(1000, 5001, size=(4, 5))
print("Original Sales Matrix (4 Products x 5 Months):\n", sales)

# a. Add 10% commission to every sales value using a vectorized operation
sales_with_commission = sales * 1.10
print("\na. Sales after adding 10% commission:\n", np.round(sales_with_commission, 2))

# b. Increase the sales of all products by 500 units using a batch operation
modified_sales = sales_with_commission + 500

# c. Calculate the total sales of each product (row-wise sum -> axis=1)
product_totals = np.sum(modified_sales, axis=1)
print("\nc. Total sales of each product (Row-wise):")
for i in range(len(product_totals)):
    print("   Product", i + 1, ":", round(product_totals[i], 2))

# d. Calculate the total sales of each month (column-wise sum -> axis=0)
monthly_totals = np.sum(modified_sales, axis=0)
print("\nd. Total sales of each month (Column-wise):")
for j in range(len(monthly_totals)):
    print("   Month", j + 1, ":", round(monthly_totals[j], 2))

# e. Identify the product having the highest total sales
highest_product = np.argmax(product_totals) + 1
print("\ne. Product with the highest total sales: Product", highest_product,
      "(Total:", round(np.max(product_totals), 2), ")")

# f. Display the modified sales matrix
print("\nf. Final Modified Sales Matrix:\n", np.round(modified_sales, 2))