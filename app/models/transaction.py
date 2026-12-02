from datetime import datetime
from dataclasses import dataclass
from decimal import Decimal


@dataclass
class Transaction:

    id : int
    title : str
    amount : Decimal
    transaction_type : str
    category : str
    description : str
    date : datetime

