class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []

    def deposit(self, amount, description=''):
        self.ledger.append({'amount': amount, 'description': description})

    def withdraw(self, amount, description=''):
        if self.check_funds(amount):
            self.ledger.append({"amount": -amount, "description": description})
            return True
        return False

    def get_balance(self):
        return sum(items["amount"] for items in self.ledger)

    def transfer(self, amount, destination):
        if self.check_funds(amount):
            self.withdraw(amount, f"Transfer to {destination.name}")
            destination.deposit(amount, f"Transfer from {self.name}")
            return True
        return False

    def check_funds(self, amount):
        if amount > self.get_balance():
            return False
        return True

    def __str__(self):
        title = self.name.center(30, "*")
        result = title + "\n"
        for item in self.ledger:
            desc = item["description"][:23]
            amount = f"{item['amount']:.2f}"
            result += f"{desc:<23}{amount:>7}\n"
        result += f"Total: {self.get_balance():.2f}"
        return result


def create_spend_chart(categories):
    chart = "Percentage spent by category\n"
    withdrawals = []

    for cat in categories:
        total = sum(
            abs(item["amount"])
            for item in cat.ledger
            if item["amount"] < 0
        )
        withdrawals.append(total)

    total_spent = sum(withdrawals)
    percentages = []

    for withdrawal in withdrawals:
        if total_spent == 0:
            percentages.append(0)
        else:
            percentages.append(int(withdrawal / total_spent * 100 / 10) * 10)

    for i in range(100, -1, -10):
        row = f"{i:>3}|"
        for percentage in percentages:
            row += " o " if percentage >= i else "   "
        row += " "
        chart += row + "\n"

    chart += "    " + "-" * (3 * len(categories) + 1) + "\n"

    max_len = max(len(cat.name) for cat in categories)

    for row in range(max_len):
        chart += "     "
        for cat in categories:
            chart += cat.name[row] + "  " if row < len(cat.name) else "   "
        if row < max_len - 1:
            chart += "\n"

    return chart
