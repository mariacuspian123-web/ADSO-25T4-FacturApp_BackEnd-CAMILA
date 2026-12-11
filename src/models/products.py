from sqlalchemy import Boolean, Column, ForeignKey, Integer, Numeric, String, Text, func
from src.models import Base, session


class Products(Base):
  __tablename__ = "products"

  id = Column(Integer, primary_key=True, autoincrement=True)
  code = Column(String(60), nullable=False, unique=True)
  name = Column(String(255), nullable=False)
  description = Column(Text, nullable=True)
  price = Column(Numeric(12, 2), nullable=False)
  stock = Column(Integer, nullable=False, default=0)
  is_active = Column(Boolean, nullable=False, default=True)
  category_id = Column(Integer, ForeignKey("categories.id"), nullable=True)

  def __init__ (self, name, price, category_id, description=None, stock=0):
    self. name = name
    self.description = description
    self.price = price
    self.stock = stock
    self.category_id = category_id

  def __repr__(self):
    return (
        f"<Product(id={self.id}, code={self.code}, name={self.name},"
        f" price={self.price}, stock={self.stock})>"
    )

  def get_paginated (page,per_page):
      total_products = session.query(func.count (Products.id)).scalar()
      products = session.query(Products).offset((page - 1) * per_page).limit (per_page).all()
      return products, total_products

  @classmethod
  def get(cls):
    return session.query(cls).all()

  def get_by_id (product_id):
    product = session.query (Products).filter_by (id=product_id).first()
    return product

  def get_by_name (name):
    product = session.query (Products).filter_by (name=name).first()
    return product
  
  def save (self): 
    session.add(self)
    session.commit()
    
  def update (self):
    session.commit()