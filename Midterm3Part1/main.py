import csv
import os

print("===== Census Data Range Average Calculator =====")

start_quarter = input("Enter Start Year-Quarter: ").strip()
end_quarter = input("Enter End Year-Quarter: ").strip()
search_data_type = input("Enter Data Type Code: ").strip()

count = 0
total = 0.0

print("\n===== Matching Records =====")

script_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(script_dir, "census_data3.csv")

with open(csv_path, "r", newline="", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)

    next(reader, None)

    for row in reader:
        year_quarter = row["time"]
        data_type_code = row["DATA_TYPE_CODE"]
        data_type_label = row["DATA_TYPE_CODE_LABEL"]
        result = row["CELL_VALUE"]
        seasonal = row["SEASONALLY_ADJ"]

        if start_quarter <= year_quarter <= end_quarter and data_type_code == search_data_type:
            print(f"{year_quarter} | {data_type_label} | {seasonal} | {result}")

            count += 1
            total += float(result)

print("\n===== Summary =====")
print("Total Matching Records:", count)

if count > 0:
    average = total / count
    print(f"Sum of Numeric Results: {total:.2f}")
    print(f"Average: {average:.2f}")
else:
    print("No matching records found.")