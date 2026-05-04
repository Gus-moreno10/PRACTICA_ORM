from flask import Flask
from flask_sqlalchemy import SQLAlchemy

# =========================
# CONFIGURACIÓN
# =========================
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///empresa.db' 
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# =========================
# MODELO USER
# =========================
class User(db.Model):
    __tablename__ = "clientes"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)
    email = db.Column(db.String, nullable=False, unique=True)

    def __repr__(self):
        return f"User('{self.name}', '{self.email}')"


# =========================
# MODELO PRODUCT
# =========================
class Product(db.Model):
    __tablename__ = "articulos"  

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)
    price = db.Column(db.Float, nullable=False)
    stock = db.Column(db.Integer, default=0)

    def __repr__(self):
        return f"Product('{self.name}', {self.price}, {self.stock})"


# =========================
# CREAR BASE DE DATOS
# =========================
def init_db():
    with app.app_context():
        db.create_all()
        print("Tablas creadas")


# =========================
# CRUD USER
# =========================
def insert_users():
    with app.app_context():
        user1 = User(name="Gustavo Moreno", email="gustavo.moreno@gmail.com")
        user2 = User(name="Luis Fernandez", email="luis.fernandez@gmail.com")

        db.session.add(user1)
        db.session.add(user2)
        db.session.commit()
        print("Usuarios insertados")


def query_users():
    with app.app_context():
        print("Todos:", User.query.all())
        print("Filtrados:", User.query.filter(User.id >= 2).all())
        print("Usuario:", User.query.filter_by(id=1).first())


def update_user():
    with app.app_context():
        user = User.query.filter_by(id=1).first()
        if user:
            user.name = "Carlos Mendoza"
            user.email = "carlos.mendoza@gmail.com"
            db.session.commit()
            print("Usuario actualizado")


def delete_user():
    with app.app_context():
        user = User.query.filter_by(id=2).first()
        if user:
            db.session.delete(user)
            db.session.commit()
            print("Usuario eliminado")


# =========================
# CRUD PRODUCT
# =========================
def insert_products():
    with app.app_context():
        p1 = Product(name="Toyota Corolla", price=20000, stock=3)
        p2 = Product(name="Honda Civic", price=25000, stock=4)

        db.session.add(p1)
        db.session.add(p2)
        db.session.commit()
        print("Productos insertados")


def query_products():
    with app.app_context():
        print("Todos:", Product.query.all())
        print("Filtrados:", Product.query.filter(Product.price > 100).all())
        print("Producto:", Product.query.filter_by(id=1).first())


def update_product():
    with app.app_context():
        product = Product.query.filter_by(id=1).first()
        if product:
            product.price = 22000
            product.stock = 5
            db.session.commit()
            print("Producto actualizado")


def delete_product():
    with app.app_context():
        product = Product.query.filter_by(id=2).first()
        if product:
            db.session.delete(product)
            db.session.commit()
            print("Producto eliminado")


# =========================
# EJECUCIÓN
# =========================
if __name__ == "__main__":
    init_db()

    print("\n--- USERS ---")
    insert_users()
    query_users()
    update_user()
    delete_user()

    print("\n--- PRODUCTS ---")
    insert_products()
    query_products()
    update_product()
    delete_product()