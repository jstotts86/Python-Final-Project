import csv
import os

print("===== Census CSV Reader =====")

try:
    script_dir = os.path.dirname(os.path.abspath(__file__))
    csv_path = os.path.join(script_dir, "census_data.csv")

    with open(csv_path, "r", newline="", encoding="utf-8-sig") as file:

        reader = csv.DictReader(file)

        next(reader, None)

        for row in reader:
            print(
                f"{row['time']} | "
                f"{row['DATA_TYPE_CODE']} | "
                f"{row['DATA_TYPE_CODE_LABEL']} | "
                f"{row['SEASONALLY_ADJ']} | "
                f"{row['CELL_VALUE']}"
            )

except FileNotFoundError:
    print("Error: census_data.csv was not found.")

except PermissionError:
    print("Error: Permission denied.")

except OSError:
    print("Error: An operating system error occurred.")

else:
    print("CSV file read successfully.")

finally:
    print("Program finished.")