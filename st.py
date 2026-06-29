"""
Method   | Endpoint                  | Mục đích
---------|---------------------------|------------------------------------------
GET      | /courses                  | Lấy danh sách tất cả khóa học
GET      | /courses/detail           | Xem chi tiết một khóa học
POST     | /courses                  | Thêm khóa học mới
PUT      | /courses/update           | Cập nhật thông tin khóa học
DELETE   | /courses/delete           | Xóa khóa học
GET      | /courses/statistics       | Thống kê tổng quan khóa học
---------|---------------------------|------------------------------------------
GET      | /courses/active           | [Mở rộng] Lấy các khóa học đang mở
GET      | /courses/upcoming         | [Mở rộng] Lấy các khóa học sắp khai giảng
"""

from fastapi import FastAPI

app = FastAPI()

# ================================================================
# DỮ LIỆU MẪU
# ================================================================
courses = [
    {"id": 1, "title": "Python Basic",    "instructor": "Thay An",   "students": 30, "status": "active",   "price": 1500000},
    {"id": 2, "title": "FastAPI Pro",     "instructor": "Co Binh",   "students": 18, "status": "active",   "price": 2000000},
    {"id": 3, "title": "MySQL Mastery",   "instructor": "Thay Cuong", "students": 25, "status": "closed",   "price": 1800000},
    {"id": 4, "title": "React Frontend",  "instructor": "Co Dung",   "students": 0,  "status": "upcoming", "price": 2200000},
    {"id": 5, "title": "Docker & DevOps", "instructor": "Thay Em",   "students": 0,  "status": "upcoming", "price": 2500000},
]

# ================================================================
# 6 ENDPOINT CHÍNH
# ================================================================

# 1. Lấy danh sách tất cả khóa học
@app.get("/courses")
def get_all_courses():
    return {
        "message": "Danh sách tất cả khóa học",
        "total": len(courses),
        "data": courses
    }


# 2. Xem chi tiết một khóa học (lấy khóa học đầu tiên làm ví dụ)
@app.get("/courses/detail")
def get_course_detail():
    return {
        "message": "Chi tiết khóa học",
        "data": courses[0]
    }


# 3. Thêm khóa học mới
@app.post("/courses")
def create_course():
    return {
        "message": "Thêm khóa học mới thành công",
        "data": {
            "id": 6,
            "title": "Java Spring Boot",
            "instructor": "Thay Phong",
            "students": 0,
            "status": "upcoming",
            "price": 1900000
        }
    }


# 4. Cập nhật thông tin khóa học
@app.put("/courses/update")
def update_course():
    return {
        "message": "Cập nhật khóa học thành công",
        "data": {
            "id": 1,
            "title": "Python Basic - Updated",
            "instructor": "Thay An",
            "students": 30,
            "status": "active",
            "price": 1700000
        }
    }


# 5. Xóa khóa học
@app.delete("/courses/delete")
def delete_course():
    return {
        "message": "Xóa khóa học thành công",
        "deleted_id": 3
    }


# 6. Thống kê tổng quan khóa học
@app.get("/courses/statistics")
def get_course_statistics():
    total        = len(courses)
    active_count = len([c for c in courses if c["status"] == "active"])
    closed_count = len([c for c in courses if c["status"] == "closed"])
    upcoming_count = len([c for c in courses if c["status"] == "upcoming"])
    total_students = sum(c["students"] for c in courses)

    return {
        "message": "Thống kê khóa học",
        "data": {
            "total_courses":   total,
            "active":          active_count,
            "closed":          closed_count,
            "upcoming":        upcoming_count,
            "total_students":  total_students
        }
    }


# ================================================================
# 2 ENDPOINT MỞ RỘNG
# ================================================================

# 7. Lấy các khóa học đang mở
@app.get("/courses/active")
def get_active_courses():
    active_list = [c for c in courses if c["status"] == "active"]

    if not active_list:
        return {
            "message": "Hiện không có khóa học nào đang mở",
            "data": []
        }

    return {
        "message": "Danh sách khóa học đang mở",
        "total": len(active_list),
        "data": active_list
    }


# 8. Lấy các khóa học sắp khai giảng
@app.get("/courses/upcoming")
def get_upcoming_courses():
    upcoming_list = [c for c in courses if c["status"] == "upcoming"]

    if not upcoming_list:
        return {
            "message": "Hiện không có khóa học nào sắp khai giảng",
            "data": []
        }

    return {
        "message": "Danh sách khóa học sắp khai giảng",
        "total": len(upcoming_list),
        "data": upcoming_list
    }