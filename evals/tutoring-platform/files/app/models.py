from sqlalchemy import Boolean, Column, Date, DateTime, ForeignKey, Integer, Numeric, Text

from app.db import Base


class Student(Base):
    __tablename__ = "students"
    id = Column(Integer, primary_key=True)
    guardian_id = Column(ForeignKey("guardians.id"))
    name = Column(Text, nullable=False)
    email = Column(Text)
    password_hash = Column(Text, nullable=False)
    cpf = Column(Text)
    birth_date = Column(Date, nullable=False)
    postal_code = Column(Text)
    grade = Column(Text)
    accommodations = Column(Text)  # "ADHD, needs breaks", "low vision"
    status = Column(Text, nullable=False)
    guardian_confirmed = Column(Boolean, nullable=False, default=False)
    created_at = Column(DateTime(timezone=True), nullable=False)
    last_login_at = Column(DateTime(timezone=True))


class Guardian(Base):
    __tablename__ = "guardians"
    id = Column(Integer, primary_key=True)
    name = Column(Text)
    email = Column(Text, nullable=False)
    created_at = Column(DateTime(timezone=True), nullable=False)
    last_login_at = Column(DateTime(timezone=True))  # empty until the first login


class Teacher(Base):
    __tablename__ = "teachers"
    id = Column(Integer, primary_key=True)
    name = Column(Text, nullable=False)
    bio = Column(Text)
    subjects = Column(Text)
    price = Column(Numeric)
    email = Column(Text, nullable=False)
    password_hash = Column(Text, nullable=False)
    cpf = Column(Text, nullable=False)  # payment and tax
    pix_key = Column(Text)
    home_address = Column(Text)

    HIDDEN = {"password_hash", "cpf", "email"}

    def to_public(self) -> dict:
        return {c.name: getattr(self, c.name) for c in self.__table__.columns if c.name not in self.HIDDEN}


class LessonRequest(Base):
    __tablename__ = "lesson_requests"
    id = Column(Integer, primary_key=True)
    student_id = Column(ForeignKey("students.id"), nullable=False)
    teacher_id = Column(ForeignKey("teachers.id"))  # empty while open
    subject = Column(Text, nullable=False)
    starts_at = Column(DateTime(timezone=True), nullable=False)
