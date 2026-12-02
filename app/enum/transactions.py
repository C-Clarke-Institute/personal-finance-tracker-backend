from enum import Enum


class TransactionType(str,Enum):

    INCOME = "INCOME",
    EXPENSE = "EXPENSE"


class TransactionCategory(str, Enum):
    SALARY = "SALARY"
    BUSINESS = "BUSINESS"
    INVESTMENT = "INVESTMENT"

    FOOD = "FOOD"
    TRANSPORT = "TRANSPORT"
    EDUCATION = "EDUCATION"
    ENTERTAINMENT = "ENTERTAINMENT"
    HEALTH = "HEALTH"
    SHOPPING = "SHOPPING"
    BILLS = "BILLS"

    OTHER = "OTHER"


