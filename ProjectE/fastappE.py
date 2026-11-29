from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {
        "message": "Grade Calculator API Running"
    }


@app.post("/grade")
def grade(data: dict):

    english = data["english"]
    maths = data["maths"]
    science = data["science"]

    total = english + maths + science

    percentage = total / 3

    if percentage >= 90:
        grade = "A"

    elif percentage >= 75:
        grade = "B"

    elif percentage >= 60:
        grade = "C"

    else:
        grade = "D"

    return {
        "total": total,
        "percentage": round(percentage,2),
        "grade": grade
    }