from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

# PHẦN 1: PHÂN TÍCH LỖI VÀ TEST CASE
# ===========================================================================================================
# BẢNG PHÂN TÍCH LỖI:
# | STT | Dữ liệu gửi lên | Kết quả hiện tại (Mã HTTP + Body) | Kết quả đúng mong muốn | Lỗi phát hiện      |
# |-----|-----------------|-----------------------------------|------------------------|--------------------|
# | 1   | order_id = 999  | 200 OK + {"message": "..."}       | 404 Not Found + Error  | Sai mã HTTP        |
# | 2   | order_id = 1    | 200 OK + Lộ profit_margin, supp_id| 200 OK + Dữ liệu sạch  | Lộ dữ liệu nhạy cảm|
# ===========================================================================================================

app = FastAPI()

orders_db = [
    {
        "id": 1,
        "customer_name": "Nguyen Van A",
        "total_amount": 1500000.0,
        "profit_margin": 0.25,     
        "supplier_id": "SUP_DELL_01" 
    },
    {
        "id": 2,
        "customer_name": "Tran Thi B",
        "total_amount": 350000.0,
        "profit_margin": 0.30,    
        "supplier_id": "SUP_LOGI_02" 
    }
]

class OrderPublic(BaseModel):
    id: int
    customer_name: str
    total_amount: float

@app.get("/orders/{order_id}", response_model=OrderPublic)
def get_order_detail(order_id: int):
    order = next((o for o in orders_db if o["id"] == order_id), None)

    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Order not found"
        )

    return order