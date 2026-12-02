from fastapi import FastAPI

app = FastAPI(
    title="Personal Expenses Tracker",
    description="REST API for managing personal incomes & expenses",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message" : "Welcome to Personal Expense Tracker API"
    }



