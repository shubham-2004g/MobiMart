import pandas as pd
import random
from datetime import datetime, timedelta


# Make the random data reproducible
random.seed(42)


# Read the store and phone data
stores_df = pd.read_csv("data/stores.csv")
phones_df = pd.read_csv("data/phones.csv")


# Check that the data was loaded correctly
print("Stores data loaded:")
print(stores_df.head())

print("\nPhones data loaded:")
print(phones_df.head())


# Create a 12-month weekly timeline
end_date = datetime.now()
start_date = end_date - timedelta(days=365)

weeks = []

current_date = start_date

while current_date <= end_date:
    weeks.append(current_date)
    current_date += timedelta(days=7)


print("\nNumber of weeks generated:", len(weeks))

print("\nFirst 5 weeks:")
for week in weeks[:5]:
    print(week.strftime("%Y-%m-%d"))


# Create an empty list to store all sales records
sales = []


# Loop through every week
for week in weeks:

    # Loop through every store
    for _, store in stores_df.iterrows():

        # Loop through every phone
        for _, phone in phones_df.iterrows():

            # Convert the phone launch date into a datetime object
            launch_date = datetime.strptime(
                phone["launch_date"],
                "%Y-%m-%d"
            )

            # Skip this phone if the sales week is before its launch date
            if week < launch_date:
                continue

            # Get the basic weekly demand for the phone
            base_demand = phone["base_weekly_demand"]

            # Get the demand multiplier for the store
            store_multiplier = store["demand_multiplier"]

            # Calculate initial demand
            expected_demand = base_demand * store_multiplier

            # Add festive season demand spike
            if week.month in [10, 11]:
                expected_demand *= 1.35

            # Add phone lifecycle effect
            if phone["lifecycle_stage"] == "New":
                expected_demand *= 1.25

            elif phone["lifecycle_stage"] == "Growth":
                expected_demand *= 1.10

            elif phone["lifecycle_stage"] == "Mature":
                expected_demand *= 1.00

            elif phone["lifecycle_stage"] == "End-of-Life":

                # Calculate how many days have passed since the phone launched
                days_since_launch = (week - launch_date).days

                # Reduce demand gradually as the phone gets older
                decline_factor = max(0.30, 1 - (days_since_launch / 1000))

                # Apply End-of-Life and time-based decline
                expected_demand *= 0.60 * decline_factor

            # Add some random variation
            random_factor = random.uniform(0.8, 1.2)

            units_sold = round(expected_demand * random_factor)

            # Make sure sales are not negative
            units_sold = max(0, units_sold)

            # Add the sales record
            sales.append({
                "week": week.strftime("%Y-%m-%d"),
                "store_id": store["store_id"],
                "phone_id": phone["phone_id"],
                "units_sold": units_sold
            })


# Convert sales data into a DataFrame
sales_df = pd.DataFrame(sales)


# Check the generated data
print("\nSales data generated!")
print(sales_df.head())

print("\nTotal sales records:", len(sales_df))
# Save the final sales data as a CSV file
sales_df.to_csv("data/sales.csv", index=False)

print("\nSales data saved successfully as data/sales.csv")