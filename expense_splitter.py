def add_expense(expenses, payer, amount, people):
    expenses.append({
        "payer": payer,
        "amount": amount,
        "people": people
    })

def calculate_balances(expenses, all_people):
    balances = {}
    for person in all_people:
        balances[person] = 0.0

    for exp in expenses:
        payer = exp["payer"]
        amount = exp["amount"]
        group = exp["people"]

        share = amount / len(group)
        balances[payer] += amount

        for person in group:
            balances[person] -= share

    return balances

def show_summary(expenses, balances):
    print("\n--- EXPENSES ---")
    for i in range(len(expenses)):
        exp = expenses[i]
        names = ", ".join(exp["people"])
        print(f"{i + 1}. {exp['payer']} paid ${exp['amount']:.2f} for [{names}]")

    print("\n--- FINAL BALANCES ---")
    for person, amount in balances.items():
        if amount > 0:
            print(f"{person:<8} gets back ${amount:.2f}")
        elif amount < 0:
            print(f"{person:<8} owes ${abs(amount):.2f}")
        else:
            print(f"{person:<8} is settled up")
    print("-----------------------")


if __name__ == "__main__":
    people = ["Ali", "Sara", "John"]
    expenses = []

    add_expense(expenses, "Ali", 300.0, ["Ali", "Sara", "John"])
    add_expense(expenses, "Sara", 150.0, ["Sara", "John"])
    add_expense(expenses, "John", 90.0, ["Ali", "Sara", "John"])

    balances = calculate_balances(expenses, people)
    show_summary(expenses, balances)
