import pytest
from main import Person, Student, Teacher, data

def test_validate_email():
    assert Person.validate_email("abc@gmai.com") is True
    assert Person.validate_email("abcgmail.com") is False

def test_student_role():
    student = Student()

    assert student.get_roles() == "Student"

def test_teacher_role():
    teacher = Teacher()

    assert teacher.get_roles() == "Teacher"

def test_student_register(monkeypatch):
    data["students"].clear()

    monkeypatch.setattr("main.save", lambda : None)
    student = Student()

    inputs = iter([
        "Aditya",
        21,
        "aditya@gmail.com",
        "101"
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    student.register()

    assert len(data["students"]) == 1
    assert data["students"][0]["name "] == "Aditya"
    assert data["students"][0]["age"] == 21
    assert data["students"][0]["email"] == "aditya@gmail.com"
    assert data["students"][0]["roll_no"] == "101"


def teacher_register():
    teacher = Teacher()

    
