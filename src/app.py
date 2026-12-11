from flask import Flask
from src.models import Base, engine
from src.models.categories import Categories
from src.routes.v1.categories_routes import categories_bp
from src.models.products import Products
from src.routes.v1.products_routes import products_bp
from src.routes.v1.clients_routes import clients_bp
from src.routes.v1.users_routes import users_bp



app = Flask(__name__)
#register the products blueprint
app.register_blueprint(categories_bp)
app.register_blueprint(products_bp)
app.register_blueprint(clients_bp)
app.register_blueprint(users_bp)

Base.metadata.create_all(engine)

@app.route("/")
def hello_world():
  return "Hello, world"


if __name__ == "__main__":
  app.run(debug=True)
