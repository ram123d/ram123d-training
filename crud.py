from model import student as Student
from schemas import studentmarkscreate
from sqlalchemy.orm import Session


def calculate_marks(student_data: studentmarkscreate):
    total = (
        student_data.html
        + student_data.css
        + student_data.javascript
        + student_data.python
        + student_data.react
    )
    avg = total // 5

    if avg >= 70:
        grade = "A grade"
    elif avg >= 60:
        grade = "B grade"
    elif avg >= 50:
        grade = "C grade"
    elif avg >= 40:
        grade = "D grade"
    elif avg >= 35:
        grade = "E grade"
    else:
        grade = "Fail"

    marks = (
        student_data.html,
        student_data.css,
        student_data.javascript,
        student_data.python,
        student_data.react,
    )
    result = "Pass" if all(mark >= 35 for mark in marks) else "Fail"

    return total, avg, grade, result


def insert_student(student_data: studentmarkscreate, db: Session):
    total, avg, grade, result = calculate_marks(student_data)
    new_student = Student(
        name=student_data.name,
        coursename=student_data.coursename,
        html=student_data.html,
        css=student_data.css,
        javascript=student_data.javascript,
        python=student_data.python,
        react=student_data.react,
        total=total,
        avg=avg,
        grade=grade,
        result=result,
    )
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return new_student


def getAllStudent(db: Session):
    return db.query(Student).all()


def getOneStudent(db: Session, student_id: int):
    return db.query(Student).filter(Student.id == student_id).first()


def deleteOneStudent(db: Session, id: int):
    student = db.query(Student).filter(Student.id == id).first()
    if student is None:
        return None

    db.delete(student)
    db.commit()
    return student


def updateonestudent(db: Session, id: int, student_data: studentmarkscreate):
    student = db.query(Student).filter(Student.id == id).first()
    if student is None:
        return None

    total, avg, grade, result = calculate_marks(student_data)

    student.name = student_data.name
    student.coursename = student_data.coursename
    student.html = student_data.html
    student.css = student_data.css
    student.javascript = student_data.javascript
    student.python = student_data.python
    student.react = student_data.react
    student.total = total
    student.avg = avg
    student.grade = grade
    student.result = result

    db.commit()
    db.refresh(student)
    return student
