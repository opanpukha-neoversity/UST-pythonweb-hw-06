from sqlalchemy import func, desc, and_
from conf.db import SessionLocal
from entity.models import Student, Group, Teacher, Subject, Grade


def select_1():
    """5 студентів із найбільшим середнім балом з усіх предметів."""
    with SessionLocal() as session:
        result = (
            session.query(
                Student.id,
                Student.fullname,
                func.round(func.avg(Grade.grade), 2).label("avg_grade")
            )
            .join(Grade, Grade.student_id == Student.id)
            .group_by(Student.id, Student.fullname)
            .order_by(desc("avg_grade"))
            .limit(5)
            .all()
        )
        return result


def select_2(subject_id: int):
    """Студент із найвищим середнім балом з певного предмета."""
    with SessionLocal() as session:
        result = (
            session.query(
                Student.id,
                Student.fullname,
                func.round(func.avg(Grade.grade), 2).label("avg_grade")
            )
            .join(Grade, Grade.student_id == Student.id)
            .filter(Grade.subject_id == subject_id)
            .group_by(Student.id, Student.fullname)
            .order_by(desc("avg_grade"))
            .first()
        )
        return result


def select_3(subject_id: int):
    """Середній бал у групах з певного предмета."""
    with SessionLocal() as session:
        result = (
            session.query(
                Group.id,
                Group.name,
                func.round(func.avg(Grade.grade), 2).label("avg_grade")
            )
            .join(Student, Student.group_id == Group.id)
            .join(Grade, Grade.student_id == Student.id)
            .filter(Grade.subject_id == subject_id)
            .group_by(Group.id, Group.name)
            .order_by(Group.name)
            .all()
        )
        return result


def select_4():
    """Середній бал на потоці (по всій таблиці оцінок)."""
    with SessionLocal() as session:
        result = session.query(func.round(func.avg(Grade.grade), 2)).scalar()
        return result


def select_5(teacher_id: int):
    """Які курси читає певний викладач."""
    with SessionLocal() as session:
        result = (
            session.query(Subject.id, Subject.name)
            .filter(Subject.teacher_id == teacher_id)
            .order_by(Subject.name)
            .all()
        )
        return result


def select_6(group_id: int):
    """Список студентів у певній групі."""
    with SessionLocal() as session:
        result = (
            session.query(Student.id, Student.fullname)
            .filter(Student.group_id == group_id)
            .order_by(Student.fullname)
            .all()
        )
        return result


def select_7(group_id: int, subject_id: int):
    """Оцінки студентів у окремій групі з певного предмета."""
    with SessionLocal() as session:
        result = (
            session.query(
                Student.id,
                Student.fullname,
                Grade.grade,
                Grade.date_received
            )
            .join(Grade, Grade.student_id == Student.id)
            .filter(
                Student.group_id == group_id,
                Grade.subject_id == subject_id
            )
            .order_by(Student.fullname, Grade.date_received)
            .all()
        )
        return result


def select_8(teacher_id: int):
    """Середній бал, який ставить певний викладач зі своїх предметів."""
    with SessionLocal() as session:
        result = (
            session.query(
                Teacher.id,
                Teacher.fullname,
                func.round(func.avg(Grade.grade), 2).label("avg_grade")
            )
            .join(Subject, Subject.teacher_id == Teacher.id)
            .join(Grade, Grade.subject_id == Subject.id)
            .filter(Teacher.id == teacher_id)
            .group_by(Teacher.id, Teacher.fullname)
            .first()
        )
        return result


def select_9(student_id: int):
    """Список курсів, які відвідує певний студент."""
    with SessionLocal() as session:
        result = (
            session.query(Subject.id, Subject.name)
            .join(Grade, Grade.subject_id == Subject.id)
            .filter(Grade.student_id == student_id)
            .distinct()
            .order_by(Subject.name)
            .all()
        )
        return result


def select_10(student_id: int, teacher_id: int):
    """Список курсів, які певному студенту читає певний викладач."""
    with SessionLocal() as session:
        result = (
            session.query(Subject.id, Subject.name)
            .join(Grade, Grade.subject_id == Subject.id)
            .filter(
                Grade.student_id == student_id,
                Subject.teacher_id == teacher_id
            )
            .distinct()
            .order_by(Subject.name)
            .all()
        )
        return result


def select_11(teacher_id: int, student_id: int):
    """Середній бал, який певний викладач ставить певному студентові."""
    with SessionLocal() as session:
        result = (
            session.query(
                Teacher.fullname,
                Student.fullname,
                func.round(func.avg(Grade.grade), 2).label("avg_grade")
            )
            .join(Subject, Subject.teacher_id == Teacher.id)
            .join(Grade, Grade.subject_id == Subject.id)
            .join(Student, Student.id == Grade.student_id)
            .filter(
                Teacher.id == teacher_id,
                Student.id == student_id
            )
            .group_by(Teacher.fullname, Student.fullname)
            .first()
        )
        return result


def select_12(group_id: int, subject_id: int):
    """Оцінки студентів у певній групі з певного предмета на останньому занятті."""
    with SessionLocal() as session:
        last_date_subquery = (
            session.query(func.max(Grade.date_received).label("last_date"))
            .join(Student, Student.id == Grade.student_id)
            .filter(
                Student.group_id == group_id,
                Grade.subject_id == subject_id
            )
            .scalar_subquery()
        )

        result = (
            session.query(
                Student.id,
                Student.fullname,
                Grade.grade,
                Grade.date_received
            )
            .join(Grade, Grade.student_id == Student.id)
            .filter(
                Student.group_id == group_id,
                Grade.subject_id == subject_id,
                Grade.date_received == last_date_subquery
            )
            .order_by(Student.fullname)
            .all()
        )
        return result


if __name__ == "__main__":
    print("select_1:", select_1())
    print("select_2:", select_2(1))
    print("select_3:", select_3(1))
    print("select_4:", select_4())
    print("select_5:", select_5(2))
    print("select_6:", select_6(1))
    print("select_7:", select_7(1, 1))
    print("select_8:", select_8(2))
    print("select_9:", select_9(1))
    print("select_10:", select_10(1, 2))
    print("select_11:", select_11(2, 1))
    print("select_12:", select_12(1, 1))
