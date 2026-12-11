from sqlalchemy import Boolean, Column, Integer, String
from src.models import Base, session


class Clients(Base):
    __tablename__ = "clients"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(150), nullable=False)
    document = Column(String(50), nullable=True)
    email = Column(String(120), nullable=True)
    phone = Column(String(40), nullable=True)
    address = Column(String(200), nullable=True)
    is_active = Column(Boolean, default=True)

    @classmethod
    def get_all(cls):
        return session.query(cls).all()

    @classmethod
    def get_by_id(cls, client_id):
        return session.query(cls).filter_by(id=client_id).first()

    @classmethod
    def get_by_email(cls, email):
        return session.query(cls).filter_by(email=email).first()

    @classmethod
    def save(cls, client):
        session.add(client)
        session.commit()
        return client

    @classmethod
    def delete(cls, client):
        session.delete(client)
        session.commit()