from models.product import Product
from db import db


class ProductRepository:
    @staticmethod
    def list_all():
        return Product.query.order_by(Product.id).all()

    @staticmethod
    def get_by_id(product_id):
        return Product.query.get(product_id)

    @staticmethod
    def create(product_data):
        product = Product(**product_data)
        db.session.add(product)
        db.session.commit()
        return product

    @staticmethod
    def update(product, data):
        for key, value in data.items():
            setattr(product, key, value)
        db.session.commit()
        return product

    @staticmethod
    def delete(product):
        db.session.delete(product)
        db.session.commit()
