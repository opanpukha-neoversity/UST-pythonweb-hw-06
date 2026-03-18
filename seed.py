import random
from datetime import datetime, timedelta

from faker import Faker

from conf.db import SessionLocal
from entity.models import Group, Student, Teacher, Subject, Grade


fake = Faker("uk_UA")


def random_date_within_last_year() -> datetime:
    end_date = datetime.now()
    start_date = end_date - timedelta(days=365)
    return fake.date_time_between(start_date=start_date, end_date=end_date)


def seed_groups(session):
    groups = [
        Group(name="AD-101"),
        Group(name="AD-102"),
        Group(name="AD-103"),
    ]
    session.add_all(groups)
    session.commit()
    return groups


def seed_teachers(session):
    count = random.randint(3, 5)
    teachers = [Teacher(fullname=fake.name()) for _ in range(count)]
    session.add_all(teachers)
    session.commit()
    return teachers


def seed_subjects(session, teachers):
    subject_names = [
        "Mathematics",
        "Physics",
        "Chemistry",
        "Biology",
        "History",
        "Programming",
        "Databases",
        "English",
    ]
    random.shuffle(subject_names)
    selected_names = subject_names[: random.randint(5, 8)]

    subjects = []
    for name in selected_names:
        teacher = random.choice(teachers)
        subjects.append(Subject(name=name, teacher_id=teacher.id))

    session.add_all(subjects)
    session.commit()
    return subjects


def seed_students(session, groups):
    count = random.randint(30, 50)
    students = []

    for _ in range(count):
        group = random.choice(groups)
        students.append(Student(fullname=fake.name(), group_id=group.id))

    session.add_all(students)
    session.commit()
    return students


def seed_grades(session, students, subjects):
    grades = []

    for student in students:
        grades_count = random.randint(10, 20)
        for _ in range(grades_count):
            subject = random.choice(subjects)
            grade = Grade(
                grade=random.randint(60, 100),
                student_id=student.id,
                subject_id=subject.id,
                date_received=random_date_within_last_year(),
            )
            grades.append(grade)

    session.add_all(grades)
    session.commit()


def main():
    with SessionLocal() as session:
        groups = seed_groups(session)
        teachers = seed_teachers(session)
        subjects = seed_subjects(session, teachers)
        students = seed_students(session, groups)
        seed_grades(session, students, subjects)

    print("Database seeded successfully.")


if __name__ == "__main__":
    main()
