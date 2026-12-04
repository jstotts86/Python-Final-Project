import csv
import os

print("===== Census Data Average Calculator =====")

search_year_quarter = input("Enter Year-Quarter: ").strip()
search_data_type = input("Enter Data Type Code: ").strip()

count = 0
total = 0.0

print("\n===== Matching Records =====")

csv_file = os.path.join(os.path.dirname(__file__), "census_data.csv")

with open(csv_file, "r", newline="", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)

    next(reader, None)

    for row in reader:
        year_quarter = row["time"]
        data_type_code = row["DATA_TYPE_CODE"]
        data_type_label = row["DATA_TYPE_CODE_LABEL"]
        result = row["CELL_VALUE"]
        seasonal = row["SEASONALLY_ADJ"]

        if (year_quarter == search_year_quarter and
                data_type_code == search_data_type):

            print(f"{year_quarter} | {data_type_label} | "
                  f"Seasonally adjusted: {seasonal} | Value: {result}")

            count += 1

            value = float(result)
            total += value

print("\n===== Summary =====")
print("Total Matching Records:", count)
print(f"Sum of Numeric Results: {total:.2f}")

if count > 0:
    average = total / count
    print(f"Average: {average:.2f}")
else:
    print("No matching records found.")
    print("Cannot calculate average.")