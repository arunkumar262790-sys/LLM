from fastapi import FastAPI
import psutil

app = FastAPI()


@app.get("/")
def home():
    return {
        "message": "System Monitoring API Running"
    }


@app.get("/utilization")
def utilization():

    cpu = psutil.cpu_percent(interval=1)

    memory = psutil.virtual_memory().percent

    disk = psutil.disk_usage('/').percent

    return {
        "cpu_usage": cpu,
        "memory_usage": memory,
        "disk_usage": disk
    }