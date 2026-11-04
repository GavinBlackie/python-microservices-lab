from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

# create app object
app = FastAPI(title="Customer Service")

# the List of customers
customers = [
{
  "customer_id": 1,
  "name": "Patrick",
  "address" : "101 Main Street"
},
{
  "customer_id": 2,
  "name": "Spongebob",
  "address" : "202 Right Street Avenue"
},
{
  "customer_id": 3,
  "name": "Squidward",
  "address" : "303 Fake Street Lane"
}]

class Customer(BaseModel):
    customer_id: int
    name: str
    address: str

# -- Endpoints --
@app.get("/")
def home():
    return {
        "message": "Welcome to Gavin's customer service!!"
    }

@app.get("/customers")
def get_all_customers():
    return customers

@app.get("/customers/{customer_id}")
def get_customer(customer_id : int):
    for c in customers:
        if c["customer_id"] == customer_id:
            return c

    # Else raise an exception, customer cannot be found
    raise HTTPException(
        status_code=404,
        detail="Customer cannot be found"
    )

@app.post("/customers")
def register_customer(new_customer : Customer):
    for c in customers:
        if c["customer_id"] == new_customer.customer_id:
            raise HTTPException(
                status_code=404,
                detail="Customer cannot be found"
            )
        
    customers.append(new_customer.model_dump())
    return {
        "message": "Successfully added a new customer!"
    }