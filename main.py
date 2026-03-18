import argparse

from sqlalchemy.exc import IntegrityError
from conf.db import SessionLocal
from entity.models import Teacher, Group, Student, Subject, Grade


MODEL_MAP = {
    "Teacher": Teacher,
    "Group": Group,
    "Student": Student,
    "Subject": Subject,
    "Grade": Grade,
}


def get_model(model_name: str):
    model = MODEL_MAP.get(model_name)
    if not model:
        raise ValueError(f"Unknown model: {model_name}")
    return model


def safe_commit(session, success_message: str):
    try:
        session.commit()
        print(success_message)
    except IntegrityError as e:
        session.rollback()
        print(f"Database integrity error: {e.orig}")
    except Exception as e:
        session.rollback()
        print(f"Unexpected error: {e}")


def create_entity(session, model_name, args):
    model = get_model(model_name)

    if model_name == "Teacher":
        obj = model(fullname=args.name)
    elif model_name == "Group":
        obj = model(name=args.name)
    elif model_name == "Student":
        obj = model(fullname=args.name, group_id=args.group_id)
    elif model_name == "Subject":
        obj = model(name=args.name, teacher_id=args.teacher_id)
    elif model_name == "Grade":
        obj = model(
            grade=args.grade,
            student_id=args.student_id,
            subject_id=args.subject_id,
        )
    else:
        raise ValueError("Unsupported model")

    session.add(obj)
    safe_commit(session, f"Created: {obj}")


def list_entities(session, model_name):
    model = get_model(model_name)
    result = session.query(model).all()
    for item in result:
        print(item)


def update_entity(session, model_name, args):
    model = get_model(model_name)
    obj = session.query(model).filter(model.id == args.id).first()

    if not obj:
        print(f"{model_name} with id={args.id} not found")
        return

    if model_name == "Teacher" and args.name:
        obj.fullname = args.name
    elif model_name == "Group" and args.name:
        obj.name = args.name
    elif model_name == "Student":
        if args.name:
            obj.fullname = args.name
        if args.group_id:
            obj.group_id = args.group_id
    elif model_name == "Subject":
        if args.name:
            obj.name = args.name
        if args.teacher_id:
            obj.teacher_id = args.teacher_id
    elif model_name == "Grade":
        if args.grade is not None:
            obj.grade = args.grade
        if args.student_id:
            obj.student_id = args.student_id
        if args.subject_id:
            obj.subject_id = args.subject_id

    safe_commit(session, f"Updated: {obj}")


def remove_entity(session, model_name, entity_id):
    model = get_model(model_name)
    obj = session.query(model).filter(model.id == entity_id).first()

    if not obj:
        print(f"{model_name} with id={entity_id} not found")
        return

    session.delete(obj)
    safe_commit(session, f"Deleted {model_name} with id={entity_id}")


def parse_args():
    parser = argparse.ArgumentParser(description="CLI CRUD for university database")

    parser.add_argument("-a", "--action", required=True, choices=["create", "list", "update", "remove"])
    parser.add_argument("-m", "--model", required=True, choices=["Teacher", "Group", "Student", "Subject", "Grade"])

    parser.add_argument("--id", type=int)
    parser.add_argument("-n", "--name", type=str)

    parser.add_argument("--group_id", type=int)
    parser.add_argument("--teacher_id", type=int)
    parser.add_argument("--student_id", type=int)
    parser.add_argument("--subject_id", type=int)
    parser.add_argument("--grade", type=int)

    return parser.parse_args()


def main():
    args = parse_args()

    with SessionLocal() as session:
        if args.action == "create":
            create_entity(session, args.model, args)

        elif args.action == "list":
            list_entities(session, args.model)

        elif args.action == "update":
            if not args.id:
                raise ValueError("For update action --id is required")
            update_entity(session, args.model, args)

        elif args.action == "remove":
            if not args.id:
                raise ValueError("For remove action --id is required")
            remove_entity(session, args.model, args.id)


if __name__ == "__main__":
    main()
