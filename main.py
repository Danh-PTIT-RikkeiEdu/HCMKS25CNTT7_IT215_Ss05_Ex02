from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
app = FastAPI()
enrollments = [
    {
        "id": 1,
        "student_id": "SV001",
        "course_id": 1
    },
    {
        "id": 2,
        "student_id": "SV002",
        "course_id": 1
    }
]
class EnrollmentCreate(BaseModel):
    student_id: str
    course_id: int
@app.post("/enrollments", status_code= status.HTTP_201_CREATED)
def create_enrollment(enrollment: EnrollmentCreate):
    for enr in enrollments:
        if enr['student_id'] == enrollment.student_id and enr['course_id'] == enrollment.course_id:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Học viên đã đăng ký khóa học này"
            )
        
    new_enrollment = {
        "id": len(enrollments) + 1,
        "student_id": enrollment.student_id,
        "course_id": enrollment.course_id
    }
    enrollments.append(new_enrollment)
    return {
        "message": "Enroll successfully",
        "data": new_enrollment
    }


# 2 test case để chứng minh API đang sai logic: 
# STT	|Dữ liệu gửi lên	                       |Kết quả hiện tại	              | Kết quả đúng mong muốn	                    |Lỗi phát hiện
# 1	    |student_id = "SV001", course_id = 1	   | API vẫn tạo bản ghi mới	      | Báo lỗi học viên đã đăng ký khóa học này	|Không kiểm tra đăng ký trùng
# 2	    |student_id = "SV002", course_id = 1	   | API vẫn tạo bản ghi mới	      | Báo lỗi học viên đã đăng ký khóa học này	|Không kiểm tra đăng ký trùng