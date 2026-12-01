from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {
        "message": "Temperature Converter API Running"
    }


@app.post("/convert")
def convert(data: dict):

    temperature = data["temperature"]
    conversion = data["conversion"]

    if conversion == "C_to_F":
        result = (temperature * 9/5) + 32

    elif conversion == "F_to_C":
        result = (temperature - 32) * 5/9

    else:
        return {
            "error": "Invalid Conversion"
        }

    return {
        "result": round(result,2)
    }