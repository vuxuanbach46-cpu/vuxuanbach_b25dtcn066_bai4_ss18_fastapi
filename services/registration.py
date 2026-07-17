from sqlalchemy.orm import Session
from datetime import datetime
from fastapi import HTTPException, status
from models.student import Student
from models.workshop import Workshop
from models.registration import Registration
from schemas.registration import RegistrationCreate


def enroll_workshop(db: Session, payload: RegistrationCreate):
    student = db.query(Student).filter(Student.id == payload.student_id).first()
    if not student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Sinh viên không tồn tại."
        )
    if student.status != "ACTIVE":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Sinh viên đang không hoạt động (INACTIVE).",
        )

    workshop = db.query(Workshop).filter(Workshop.id == payload.workshop_id).first()
    if not workshop:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Workshop không tồn tại."
        )

    if workshop.status != "UPCOMING":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Workshop đã đóng hoặc bị hủy.",
        )
    if workshop.start_time < datetime.utcnow():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Workshop đã bắt đầu, không thể đăng ký.",
        )

    duplicate = (
        db.query(Registration)
        .filter(
            Registration.student_id == payload.student_id,
            Registration.workshop_id == payload.workshop_id,
            Registration.status == "CONFIRMED",
        )
        .first()
    )
    if duplicate:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Sinh viên đã đăng ký workshop này rồi.",
        )

    current_count = (
        db.query(Registration)
        .filter(
            Registration.workshop_id == payload.workshop_id,
            Registration.status == "CONFIRMED",
        )
        .count()
    )
    if current_count >= workshop.maximum_participants:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Workshop đã đạt tối đa số lượng người tham gia.",
        )

    registration = Registration(
        student_id=payload.student_id, workshop_id=payload.workshop_id
    )
    db.add(registration)
    db.commit()
    db.refresh(registration)
    return registration


def cancel_registration(db: Session, registration_id: int):
    reg = db.query(Registration).filter(Registration.id == registration_id).first()
    if not reg:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Bản đăng ký không tồn tại."
        )
    if reg.status == "CANCELLED":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Đăng ký này đã được hủy từ trước.",
        )

    reg.status = "CANCELLED"
    db.commit()
    db.refresh(reg)
    return reg


def get_student_workshops_list(db: Session, student_id: int):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Sinh viên không tồn tại."
        )

    workshops = (
        db.query(Workshop)
        .join(Registration, Workshop.id == Registration.workshop_id)
        .filter(
            Registration.student_id == student_id, Registration.status == "CONFIRMED"
        )
        .all()
    )

    return {
        "student_id": student.id,
        "full_name": student.full_name,
        "workshops": workshops,
    }


def get_workshop_students_list(db: Session, workshop_id: int):
    workshop = db.query(Workshop).filter(Workshop.id == workshop_id).first()
    if not workshop:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Workshop không tồn tại."
        )

    students = (
        db.query(Student)
        .join(Registration, Student.id == Registration.student_id)
        .filter(
            Registration.workshop_id == workshop_id, Registration.status == "CONFIRMED"
        )
        .all()
    )

    return {"workshop_id": workshop.id, "title": workshop.title, "students": students}
