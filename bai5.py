# Quản lý sản phẩm


from fastapi import FastAPI

app = FastAPI(
    title="Product managet API",
    description="Hệ thống cấu hình API cho quản lý sản phẩm",
    version="1.0.0",
)

products = [
    {"id": 1, "name": "iPhone 15 Pro", "price": 1000, "quantity": 15},
    {"id": 2, "name": "MacBook Air M3", "price": 1200, "quantity": 0},  # Hết hàng
    {"id": 3, "name": "AirPods Pro 2", "price": 250, "quantity": 40},
]


# Lấy toàn bộ
@app.get("/products")
def get_all_product():
    return {
        "status": "success",
        "message": "Lấy danh sách sản phẩm thành công",
        "data": products,
    }


# Lấy chi tiết sản phẩm
@app.get("/products/detail")
def get_product_detail():
    return {
        "status": "success",
        "message": "Lấy sản phẩm 1 thành công",
        "data": products[0],
    }


# thêm mới
@app.post("/products/add")
def add_product():
    return {"status": "success", "message": "Thêm thông tin sản phẩm thành công"}


# Cập nhật
@app.put("/products/update")
def update_product():
    return {"status": "success", "message": "Cập nhật thông tin sản phẩm thành công"}


# Xóa
@app.delete("/products/delete")
def delete_product():
    return {"status": "success", "message": "Xóa thông tin sản phẩm thành công"}


# xem báo cáo và thống kê kho hàng tổng quan
@app.get("/products/statistics")
def get_product_statistics():
    return {
        "status": "success",
        "message": "--- BÁO CÁO & THỐNG KÊ ---",
        "data": {
            "total_product": len(products),
            "total_stocs": sum(p["quantity"] for p in products),
        },
    }


# Lấy sản phẩm mới nhất
@app.get("/products/newest")
def get_product_newest():
    return {
        "status": "success",
        "message": " thông tin sản phẩm mới nhất",
        "data": products[-1],
    }


# lấy sản phẩm tồn kho nhiều nhất
@app.get("/products/popular")
def get_product_popular():
    return {
        "status": "success",
        "message": "---- SẢN PHẨM ĐƯỢC BÁN NHIỀU NHẤT ----",
        "data": max(products, key=lambda p: p["quantity"]),
    }


