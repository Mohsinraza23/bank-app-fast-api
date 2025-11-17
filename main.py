from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

users = {
    "mohsin": {"pin": 1234, "balance": 5000},
    "ali": {"pin": 1111, "balance": 3000},
    "hamza": {"pin": 2222, "balance": 10000}
}

class AuthRequest(BaseModel):
    name: str
    pin_number: int

@app.post("/authenticate")
async def authenticate_user(request: AuthRequest):
    user = users.get(request.name)
    if user and user["pin"] == request.pin_number:
        return {"name": request.name, "bank_balance": user["balance"]}
    return {"error": "Invalid Credentials"}

class DepositRequest(BaseModel):
    name: str
    amount: float

@app.post("/deposit")
async def deposit_funds(request: DepositRequest):
    user = users.get(request.name)
    if user:
        user["balance"] += request.amount
        return {"name": request.name, "bank_balance": user["balance"]}
    return {"error": "User not found"}

class TransferRequest(BaseModel):
    sender_name: str
    sender_pin: int
    recipient_name: str
    amount: float

@app.post("/bank-transfer")
async def bank_transfer(request: TransferRequest):
    sender = users.get(request.sender_name)
    recipient = users.get(request.recipient_name)

    if not sender or sender["pin"] != request.sender_pin:
        return {"error": "Invalid sender credentials"}

    if not recipient:
        return {"error": "Recipient not found"}

    if sender["balance"] < request.amount:
        return {"error": "Insufficient funds"}

    sender["balance"] -= request.amount
    recipient["balance"] += request.amount

    return {
        "message": "Transfer successful",
        "sender_balance": sender["balance"],
        "recipient_balance": recipient["balance"]
    }

@app.get("/")
async def read_root():
    return {"message": "Bank API running"}
