from sqlalchemy import Boolean, Column, Integer, String
from werkzeug.security import check_password_hash, generate_password_hash
from src.models import Base, session


class Users(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(120), nullable=False)
    email = Column(String(120), nullable=False, unique=True)
    password_hash = Column(String(255), nullable=False)
    role = Column(String(40), nullable=False, default="user")
    is_active = Column(Boolean, default=True)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    @classmethod
    def get_all(cls):
        return session.query(cls).all()

    @classmethod
    def get_by_id(cls, user_id):
        return session.query(cls).filter_by(id=user_id).first()

    @classmethod
    def get_by_email(cls, email):
        return session.query(cls).filter_by(email=email).first()

    @classmethod
    def save(cls, user):
        try:
            session.add(user)
            session.commit()
            session.refresh(user)
            return user
        except Exception:
            session.rollback()
            raise

    @classmethod
    def delete(cls, user):
        try:
            session.delete(user)
            session.commit()
        except Exception:
            session.rollback()
            raise  
        