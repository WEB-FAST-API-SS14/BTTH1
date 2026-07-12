from fastapi import FastAPI
from routers import product
from database import engine, Base

# Tạo bảng trong DB
Base.metadata.create_all(bind=engine)

app = FastAPI()

# Gắn router vào app
app.include_router(product.router)

@app.get("/")
def root():
    return {"message": "Welcome to Product Management API"}