from fastapi import FastAPI, Query, HTTPException

app = FastAPI(title="Simple Calculator API")

@app.get("/")
def read_root():
    return {"message": "Welcome to the Simple Calculator API! Use /calculate endpoint."}

@app.get("/calculate")
def calculate(
    operation: str = Query(..., description="Operation: add, subtract, multiply, divide"),
    a: float = Query(..., description="First number"),
    b: float = Query(..., description="Second number")
):
    if operation == "add":
        result = a + b
    elif operation == "subtract":
        result = a - b
    elif operation == "multiply":
        result = a * b
    elif operation == "divide":
        if b == 0:
            raise HTTPException(status_code=400, detail="Division by zero is not allowed")
        result = a / b
    else:
        raise HTTPException(status_code=400, detail="Invalid operation. Use add, subtract, multiply, divide.")

    return {
        "operation": operation,
        "a": a,
        "b": b,
        "result": result
    }
