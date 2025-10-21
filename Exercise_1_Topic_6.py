def total_salary(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            total = 0
            count = 0

            for line in file:
                parts = line.strip().split(",")
                if len(parts) == 2:
                    try:
                        salary = float(parts[1])
                        total += salary
                        count += 1
                    except ValueError:
                        continue

            if count == 0:
                return (0, 0)

            average = total / count
            return total, average

    except FileNotFoundError:
        print(f"Error: file '{path}' not found.")
        return (0, 0)
    except Exception as e:
        print(f"An error occurred while reading the file: {e}")
        return (0, 0)

total, average = total_salary("salary.txt")
print(f"The total amount of wages: {total}, Average salary: {average}")
