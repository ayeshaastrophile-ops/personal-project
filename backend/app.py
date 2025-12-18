from flask import Flask, jsonify, request
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)
CORS(app)

# Database Config
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(BASE_DIR, 'products.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Models
class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=False)
    price = db.Column(db.Float, nullable=False)
    image_url = db.Column(db.String(255), nullable=True)

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'price': self.price,
            'image_url': self.image_url
        }

class Order(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    product_id = db.Column(db.Integer, db.ForeignKey('product.id'), nullable=False)
    customer_name = db.Column(db.String(100), nullable=False)
    customer_address = db.Column(db.Text, nullable=False)
    customer_email = db.Column(db.String(100), nullable=False)

    def to_dict(self):
        return {
            'id': self.id,
            'product_id': self.product_id,
            'customer_name': self.customer_name,
            'customer_address': self.customer_address,
            'customer_email': self.customer_email
        }

# Routes
@app.route('/api/products', methods=['GET'])
def get_products():
    products = Product.query.all()
    return jsonify([p.to_dict() for p in products])

@app.route('/api/products/<int:id>', methods=['GET'])
def get_product(id):
    product = Product.query.get_or_404(id)
    return jsonify(product.to_dict())

@app.route('/api/orders', methods=['POST'])
def place_order():
    data = request.json
    try:
        new_order = Order(
            product_id=data['product_id'],
            customer_name=data['customer_name'],
            customer_address=data['customer_address'],
            customer_email=data['customer_email']
        )
        db.session.add(new_order)
        db.session.commit()
        return jsonify({'message': 'Order placed successfully', 'order': new_order.to_dict()}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 400

# Seeding Data
def seed_data():
    if Product.query.first() is None:
        products = [
            Product(
                name="Premium Wireless Headphones",
                description="Experience crystal clear sound with our noise-cancelling wireless headphones. 30-hour battery life.",
                price=199.99,
                image_url="https://images.unsplash.com/photo-1505740420928-5e560c06d30e?q=80&w=1000&auto=format&fit=crop"
            ),
            Product(
                name="Minimalist Smart Watch",
                description="Track your fitness and sleep with this sleek, minimalist smart watch. Waterproof and durable.",
                price=149.50,
                image_url="https://images.unsplash.com/photo-1523275335684-37898b6baf30?q=80&w=1000&auto=format&fit=crop"
            ),
            Product(
                name="Ergonomic Office Chair",
                description="Work in comfort with this fully adjustable ergonomic office chair. Lumbar support included.",
                price=299.00,
                image_url="https://images.unsplash.com/photo-1580480055273-228ff5388ef8?q=80&w=1000&auto=format&fit=crop"
            ),
             Product(
                name="Mechanical Keyboard",
                description="Tactile switches for the ultimate typing experience. customizable RGB backlighting.",
                price=120.00,
                image_url="https://images.unsplash.com/photo-1587829741301-dc798b91a603?q=80&w=1000&auto=format&fit=crop"
            )
        ]
        db.session.add_all(products)
        db.session.commit()
        print("Database seeded!")

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        seed_data()
    app.run(debug=True, port=5000)
