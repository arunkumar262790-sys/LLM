from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {
        "message": "Calculator API Running"
    }


@app.post("/calculate")
def calculate(data: dict):

    num1 = data["num1"]
    num2 = data["num2"]
    operation = data["operation"]

    if operation == "add":
        result = num1 + num2

    elif operation == "subtract":
        result = num1 - num2

    elif operation == "multiply":
        result = num1 * num2

    elif operation == "divide":

        if num2 == 0:
            return {
                "error": "Division by zero not allowed"
            }

        result = num1 / num2

    else:
        return {
            "error": "Invalid operation"
        }

    return {
        "result": result
    }