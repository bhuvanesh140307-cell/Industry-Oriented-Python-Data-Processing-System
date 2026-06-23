import pandas as pd

# Step 1: Load Dataset
file_name = "sales_data.csv"

try:
    if file_name.endswith(".csv"):
        df = pd.read_csv(file_name)
    else:
        df = pd.read_excel(file_name)

    print("Original Data:")
    print(df)

    # Step 2: Data Cleaning

    # Fill missing Quantity with 0
    df['Quantity'] = df['Quantity'].fillna(0)

    # Fill missing Price with average price
    df['Price'] = df['Price'].fillna(df['Price'].mean())

    # Remove duplicate rows
    df = df.drop_duplicates()

    # Step 3: Data Validation

    df = df[(df['Quantity'] >= 0) & (df['Price'] >= 0)]

  


    df['Total_Sales'] = df['Quantity'] * df['Price']

    

    total_revenue = df['Total_Sales'].sum()
    total_orders = len(df)

    if total_orders > 0:
        average_order_value = total_revenue / total_orders
    else:
        average_order_value = 0

    
    product_sales = df.groupby('Product')['Total_Sales'].sum()



    report = pd.DataFrame({
        'Metric': [
            'Total Revenue',
            'Total Orders',
            'Average Order Value'
        ],
        'Value': [
            total_revenue,
            total_orders,
            average_order_value
        ]
    })

    
    with pd.ExcelWriter("Business_Report.xlsx") as writer:
        df.to_excel(
            writer,
            sheet_name="Cleaned_Data",
            index=False
        )

        product_sales.to_excel(
            writer,
            sheet_name="Product_Sales"
        )

        report.to_excel(
            writer,
            sheet_name="Summary",
            index=False
        )

    print("\nReport Generated Successfully!")
    print("File Name: Business_Report.xlsx")

    print("\nBusiness Metrics")
    print("Total Revenue:", total_revenue)
    print("Total Orders:", total_orders)
    print("Average Order Value:", average_order_value)

except FileNotFoundError:
    print("Error: Dataset file not found!")

except Exception as e:
    print("Error:", e)