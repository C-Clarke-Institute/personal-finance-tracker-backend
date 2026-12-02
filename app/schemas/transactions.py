from datetime import datetime, date
from decimal import Decimal
from enum import Enum
from typing import Literal

from pydantic import BaseModel, Field, field_validator, model_validator, ConfigDict

from app.enum.transactions import TransactionType, TransactionCategory


class TransactionFields(BaseModel):

    title : str = Field(min_length=3, max_length=50)
    amount : Decimal = Field(gt=0,max_digits=10, decimal_places=2)
    transaction_type : TransactionType
    category : TransactionCategory
    description : str = Field(max_length=200)
    date : datetime

    @field_validator("title")
    @classmethod
    def validate_title(cls, value):
        value = value.strip()

        if not value:
            raise ValueError("Title cannot be empty")

        if value.isdigit():
            raise ValueError("Title Cannot contain only numbers")

        return value

    # @classmethod
    # @field_validator("category")
    # def validate_category(cls,value):
    #
    #     allowed_categories = [
    #         "SALARY", "BUSINESS", "INVESTMENT", "FOOD", "TRANSPORT",
    #         "EDUCATION", "ENTERTAINMENT", "HEALTH", "SHOPPING", "BILLS", "OTHER"
    #     ]
    #
    #     value = value.strip()
    #
    #     if value not in allowed_categories:
    #         raise ValueError("Invalid Category")
    #
    #     return value


    @model_validator(mode="after")
    def validate_transaction(self):

        if self.date > datetime.today():
            raise ValueError("Transaction date cannot be in the Future")

        income_categories = {
            TransactionCategory.BUSINESS,
            TransactionCategory.SALARY,
            TransactionCategory.INVESTMENT,
            TransactionCategory.OTHER
        }

        expenses_categories = {
            TransactionCategory.FOOD,
            TransactionCategory.TRANSPORT,
            TransactionCategory.EDUCATION,
            TransactionCategory.ENTERTAINMENT,
            TransactionCategory.HEALTH,
            TransactionCategory.SHOPPING,
            TransactionCategory.BILLS,
            TransactionCategory.OTHER
        }

        if self.transaction_type == "INCOME" :
            if self.category not in income_categories:
                raise  ValueError("Invalid category for income transaction")

        if self.transaction_type == "EXPENSE" :
            if self.category not in expenses_categories:
                raise  ValueError("Invalid category for expense transaction")

        return self

class TransactionCreate(TransactionFields):
    pass

class TransactionUpdate(TransactionFields):
    pass

class TransactionResponse(TransactionFields):

    model_config = ConfigDict(from_attributes=True)
    id : int


class FinancialSummaryResponse(BaseModel) :

    total_income : Decimal
    total_expenses : Decimal
    balance : Decimal
    total_transactions : int





