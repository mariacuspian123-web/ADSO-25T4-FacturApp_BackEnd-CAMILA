from sqlalchemy import Column, ForeignKey, Integer, Numeric
from src.models import Base, session


class InvoiceDetails(Base):
    __tablename__ = "invoice_details"

    id = Column(Integer, primary_key=True, autoincrement=True)
    invoice_id = Column(Integer, ForeignKey("invoices.id"), nullable=False)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    quantity = Column(Integer, nullable=False, default=1)
    unit_price = Column(Numeric(12, 2), nullable=False)
    subtotal = Column(Numeric(12, 2), nullable=False)

    def calculate_subtotal(self):
        self.subtotal = (self.unit_price or 0) * (self.quantity or 0)

    @classmethod
    def get_all(cls):
        return session.query(cls).all()

    @classmethod
    def get_by_id(cls, detail_id):
        return session.query(cls).filter_by(id=detail_id).first()

    @classmethod
    def get_by_invoice_id(cls, invoice_id):
        return session.query(cls).filter_by(invoice_id=invoice_id).all()

    @classmethod
    def save(cls, detail):
        try:
            detail.calculate_subtotal()
            session.add(detail)
            session.commit()
            session.refresh(detail)
            return detail
        except Exception:
            session.rollback()
            raise

    @classmethod
    def delete(cls, detail):
        try:
            session.delete(detail)
            session.commit()
        except Exception:
            session.rollback()
            raise