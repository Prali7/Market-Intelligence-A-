import csv


def load_data():
    data = []

    with open("data/agricultural_data.csv", "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            data.append(row)

    return data


def average_price(data, crop, price_type):
    prices = []

    for row in data:
        if row["crop"].lower() == crop.lower():
            prices.append(float(row[price_type]))

    if len(prices) == 0:
        return None

    return sum(prices) / len(prices)


def highest_price(data, crop, price_type):
    prices = []

    for row in data:
        if row["crop"].lower() == crop.lower():
            prices.append(float(row[price_type]))

    if len(prices) == 0:
        return None

    return max(prices)


def lowest_price(data, crop, price_type):
    prices = []

    for row in data:
        if row["crop"].lower() == crop.lower():
            prices.append(float(row[price_type]))

    if len(prices) == 0:
        return None

    return min(prices)


def main():
    data = load_data()

    print("===== NAAMII Agricultural Analytics =====")
    print("1. Average retail price")
    print("2. Highest retail price")
    print("3. Lowest retail price")

    choice = input("Choose an option (1-3): ")
    crop = input("Enter crop name: ")

    if choice == "1":
        result = average_price(data, crop, "retail_price")
        label = "Average retail price"

    elif choice == "2":
        result = highest_price(data, crop, "retail_price")
        label = "Highest retail price"

    elif choice == "3":
        result = lowest_price(data, crop, "retail_price")
        label = "Lowest retail price"

    else:
        print("Invalid option!")
        return

    if result is None:
        print("Crop not found in dataset.")

    else:
        print(label, "of", crop, "=", round(result, 2))


if __name__ == "__main__":
    main()