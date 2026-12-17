from fastapi import Depends, FastAPI, HTTPException
from database import get_db, engine, Base
from schemas import studentmarkscreate, studentmarksResponse
from sqlalchemy.orm import Session
import model
import crud
from fastapi.middleware.cors import CORSMiddleware 
# Create database tables
Base.metadata.create_all(bind=engine)

# Create FastAPI application
app = FastAPI(
    title="Student Marks API",
    description="Studentmarks CRUD Application",
    version="1.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)
@app.get("/test")
def home():
    return{
        "message":"Welcome To Studentmarks Application"
    }
@app.post("/save",response_model=studentmarksResponse)
def saveProduct(student:studentmarkscreate,db:Session=Depends(get_db)):
    return crud.insert_student(student, db)
@app.get("/save", response_model=studentmarksResponse)
def getone(student_id: int, db: Session = Depends(get_db)):
    student = crud.getOneStudent(db, student_id)
    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    return student
@app.get("/all", response_model=list[studentmarksResponse])
def getAll(db: Session = Depends(get_db)):
    return crud.getAllStudent(db)

@app.delete("/save")
def deleteone(student_id: int, db: Session = Depends(get_db)):
    student = crud.deleteOneStudent(db, student_id)
    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    return {"message": "Student deleted successfully"}

@app.delete("/save")
def deleteonebyquery(id: int, db: Session = Depends(get_db)):
    student = crud.deleteOneStudent(db, id)
    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    return {"message": "Student deleted successfully"}
@app.put("/update", response_model=studentmarksResponse)
def updateone(student_id: int, student_data: studentmarkscreate, db: Session = Depends(get_db)):
    student = crud.updateonestudent(db, student_id, student_data)
    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    return student