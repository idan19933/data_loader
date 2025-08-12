from fastapi import FastAPI
from app.data_loader import DataLoader

app = FastAPI()
loader = DataLoader()

@app.get("/data")
def get_data():
    return {"data": loader.get_data()}

