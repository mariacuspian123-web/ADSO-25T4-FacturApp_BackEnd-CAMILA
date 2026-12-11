from flask import Flask
from src.models import Base, engine
from src.models.categories import Categories
from src.routes.v1.categories_routes import categories_bp
from src.models.products import Products
from src.routes.v1.products_routes import products_bp
from src.routes.v1.clients_routes import clients_bp

 

app = Flask(__name__)
app.register_blueprint (products_bp) #register the products blueprint

Base.metadata.create_all(engine)

@app.route("/")
def hello_world():
  return "Hello, world"


if __name__ == "__main__":
  app.run(debug=True)
