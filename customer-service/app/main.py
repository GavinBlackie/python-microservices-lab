from fastapi import FastAPI, HTTPException

# create app object
app = FastAPI(title="Customer Service")

# the List of customers
customers = []

# -- Endpoints --
@app.get("/customers")
def get_all_customers():
    return customers

@app.get("/customers/{id}")
def get_customer(customer_id):
    for c in customers:
        if c["id"] == customer_id:
            return c

    # Else raise an exception, customer cannot be found
    raise HTTPException(
        status_code=404,
        detail="Customer cannot be found"
    )

@app.post("/customers")
def register_customer(new_customer):
    for c in customers:
        if c["id"] == new_customer["id"]:
            raise HTTPException(
                status_code=404,
                detail="Customer cannot be found"
            )
    customers.append(new_customer)