import os #allows python to work with folder and files
import pandas as pd # is a library to read manipulate and save csv files

raw_folder = "raw_data"
files = [f for f in os.listdir(raw_folder) if f.endswith('.csv')]
print("found csv files:", files)

first_file = files[0]
df = pd.read_csv(os.path.join(raw_folder, first_file))
print(f"first 5 rows of {first_file}:")
print(df.head(5))

df['total_value'] = df['quantity'] * df['unit_price']
print("After adding total_value column:")
print(df.head(5))

processed_path = os.path.join("processed_data", first_file.replace(".csv", "-processed.csv"))
df.to_csv(processed_path, index=False)

print(f"{first_file} processed and save to {processed_path}")


for file in files:
    print(f"Processing {file}...")
    df = pd.read_csv(os.path.join(raw_folder, file))
    print("First 5 rows:")
    print(df.head())

    # Calculate total value
    df['total_value'] = df['quantity'] * df['unit_price']

    # Save processed CSV
    processed_path = os.path.join("processed_data", file.replace(".csv", "_processed.csv"))
    df.to_csv(processed_path, index=False)

    print(f"{file} processed and saved to {processed_path}\n")

all_totals = []

for file in files:
    processed_file = os.path.join("processed_data", file.replace(".csv", "_processed.csv"))
    df = pd.read_csv(processed_file)
    all_totals.append(df['total_value'].sum())

# Total inventory value across all stores
total_inventory_value = sum(all_totals)

# Total number of items across all stores
total_items = sum([
    pd.read_csv(os.path.join("processed_data", f.replace(".csv", "_processed.csv")))['quantity'].sum()
    for f in files
])

print("--- Inventory Summary ---")
print("Total Inventory Value Across Stores:", total_inventory_value)
print("Total Number of Items Across Stores:", total_items)

# Save summary to a CSV
summary = pd.DataFrame({
    "total_inventory_value": [total_inventory_value],
    "total_items": [total_items]
})

summary.to_csv("inventory_summary.csv", index=False)

print("Inventory summary saved to inventory_summary.csv")

