"""
Todo's by Ahum Maitra : (Extra feature included)

Account number should be 15 digits only
Owner names should include a Title, ex : (Mr . James Clear)
If balance have no decimals then add .00
Types of bank accounts are - Normal, Premium, Half-Crispy, Greatly, VIP, World's best
"""


class Account:
    def __init__(self, number: str, owner: str, balance: float, acc_type: str) -> None:
        self.number = number
        self.owner = owner
        self.balance = balance
        self.acc_type = acc_type

    def get_balance(self) -> str:
        return f"{self.number} has ${self.balance:.2f}"

    def deposit(self, amount: int | float):
        if amount < 0:
            return f"Please enter positive value"
        else:
            self.balance += amount * 1.05
            return f"{self.owner} deposited {amount:2f} and your new balance is {self.balance:.2f} (with interest of 5%)"

    def withdraw(self, amount: int | float):
        check = self.balance - amount

        if check < 0:
            return f"Sorry, {self.owner}. You cannot withdraw money because your balance is not sufficient. You asked withdrawn for {amount:.2f} and your current balance is {self.balance:.2f}"

        else:
            self.balance -= amount
            return f"{self.owner} withdrawn {amount:.2f} and your new balance is {self.balance:.2f}"

    def transfer(self, amount: int | float, name: "Account") -> str:
        check = self.balance - amount

        if check < 0:
            return f"Sorry, {self.owner}. You cannot transfer ${amount:.2f} to {name.owner} because your balance is not sufficient."

        else:
            self.balance -= amount
            name.balance += amount

            return f"{self.owner} just transferred {amount:.2f} to {name.owner} and {self.owner}'s current balance is {self.balance:.2f}"

    def validate(self):

        if len(self.number) != 15 or not self.number.isdigit():
            self.number = None
            raise ValueError(f"The bank account number should be 15 digits...")

        Valid_types = [
            "Normal",
            "Premium",
            "Half-Crispy",
            "Greatly",
            "Premium",
            "World's best",
        ]
        Titles: list = [
            "Mr.",
            "Mrs.",
            "Ms.",
            "Dr.",
            "Esq.",
            "Miss",
            "Prof.",
            "Prog.",
        ]

        if not any(title in self.owner for title in Titles):
            raise TypeError("owner's name must include a title!")

        if self.acc_type not in Valid_types:
            raise TypeError("Please enter a proper valid account type!")

        if self.balance == int(self.balance):
            self.balance = float(self.balance)

        print("All checks are complete no errors are found")
        return True
