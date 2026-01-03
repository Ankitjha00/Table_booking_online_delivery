import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("Dataset .csv")

# Percentage calculation
table_booking_percentage = (df['Has Table booking'].value_counts() / len(df)) * 100
online_delivery_percentage = (df['Has Online delivery'].value_counts() / len(df)) * 100

print("Table Booking Percentage:")
print(table_booking_percentage)

print("\nOnline Delivery Percentage:")
print(online_delivery_percentage)

# Average rating comparison
avg_rating_table = df.groupby('Has Table booking')['Aggregate rating'].mean()
print("\nAverage Rating (Table Booking vs No Booking):")
print(avg_rating_table)

avg_rating_table.plot(kind='bar')
plt.title("Average Rating Comparison")
plt.xlabel("Has Table Booking")
plt.ylabel("Average Rating")
plt.show()

# Online delivery vs price range
price_delivery = pd.crosstab(df['Price range'], df['Has Online delivery'])
print("\nOnline Delivery vs Price Range:")
print(price_delivery)

price_delivery.plot(kind='bar', stacked=True)
plt.title("Online Delivery Availability Across Price Ranges")
plt.xlabel("Price Range")
plt.ylabel("Number of Restaurants")
plt.show()