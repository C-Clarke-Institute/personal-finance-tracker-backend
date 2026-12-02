import json
from datetime import datetime
from decimal import Decimal
from pathlib import Path

from app.models.transaction import Transaction


class FileBasedTransactionRepository:

    def __init__(self):

        self.file_path = (Path(__file__).resolve().parent.parent
                           / "storage"
                           / "transactions.txt")

        if not self.file_path.exists():
            self.file_path.parent.mkdir(parents=True,exist_ok=True)
            self.file_path.write_text("[]")


    def get_all(self):

        with open(self.file_path, "r")  as  file:
            data = json.load(file)

        transactions = []

        for item in data:

            transaction = Transaction(
                id=item["id"],
                title=item["title"],
                amount=Decimal(str(item["amount"])),
                transaction_type=item["transaction_type"],
                category=item["category"],
                description=item["description"],
                date=datetime.fromisoformat(item["date"])
            )

            transactions.append(transaction)

        return transactions

    def save_all(self, transactions):

        data = []

        for transaction in transactions:

            data.append({
                "id" : transaction.id,
                "title" : transaction.title,
                "amount" : str(transaction.amount),
                "transaction_type" : transaction.transaction_type,
                "category" : transaction.category,
                "description" : transaction.description,
                "date" : transaction.date.isoformat()
            })

            with open(self.file_path, "w") as file :
                json.dump(data,file, indent=4)


