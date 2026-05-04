# Customer Segmentation Tool

def segment_customer(total_spent):
    if total_spent >= 10000:
        return "High Value Customer 💎"
    elif total_spent >= 5000:
        return "Medium Value Customer ⭐"
    else:
        return "Low Value Customer"


def main():
    print("🛍️ Customer Segmentation Tool\n")

    num_customers = int(input("Enter number of customers: "))

    customers = []

    for i in range(num_customers):
        print(f"\nCustomer {i+1}")
        name = input("Enter customer name: ")
        total_spent = float(input("Enter total amount spent (₹): "))

        segment = segment_customer(total_spent)

        customers.append({
            "name": name,
            "spent": total_spent,
            "segment": segment
        })

    print("\n📊 Customer Segmentation Results\n")

    for c in customers:
        print(f"Name: {c['name']}")
        print(f"Total Spent: ₹{c['spent']}")
        print(f"Segment: {c['segment']}")
        print("-" * 30)


if __name__ == "__main__":
    main()