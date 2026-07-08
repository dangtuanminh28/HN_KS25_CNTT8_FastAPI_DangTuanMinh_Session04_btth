from fastapi import FastAPI

app = FastAPI()

courses = [
    {
        "id": 1,
        "name": "Python Basic",
        "category": "backend",
        "price": 3000000,
        "mode": "online"
    },
    {
        "id": 2,
        "name": "Java Web",
        "category": "backend",
        "price": 5000000,
        "mode": "offline"
    },
    {
        "id": 3,
        "name": "Web Frontend",
        "category": "frontend",
        "price": 4000000,
        "mode": "online"
    }
]

@app.get("/courses")
def get_courses():
    return {
        "message": "Lấy danh sách khóa học thành công", 
        "data": courses
    }

@app.get("/courses/search")
def search_courses(mode: str = None, category: str = None):
    if not mode and not category:
        return {
            "message": "Lấy danh sách khóa học thành công", 
            "data": courses
        }
    
    filtered_result = []
    
    for cour in courses:
        if mode and category:
            if cour["mode"] == mode and cour["category"] == category:
                filtered_result.append(cour)
        elif mode:
            if cour["mode"] == mode:
                filtered_result.append(cour)
        elif category:
            if cour["category"] == category:
                filtered_result.append(cour)
                
    return {
        "message": "Lọc danh sách khóa học thành công", 
        "data": filtered_result
    }

@app.get("/courses/{course_id}")
def get_course_detail(course_id: int):
    found_course = None
    
    for c in courses:
        if c["id"] == course_id:
            found_course = c
            
    if found_course is not None:
        return {
            "message": "Tìm thấy khóa học",
            "data": found_course
        }
    else:
        return {
            "message": "Không tìm thấy khóa học"
        }