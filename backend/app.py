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
    
    # Aircraft-specific columns
    country = db.Column(db.String(100), nullable=True)
    year = db.Column(db.Integer, nullable=True)
    length = db.Column(db.Float, nullable=True)
    width = db.Column(db.Float, nullable=True)
    wing_span = db.Column(db.Float, nullable=True)

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'price': self.price,
            'image_url': self.image_url,
            'country': self.country,
            'year': self.year,
            'length': self.length,
            'width': self.width,
            'wing_span': self.wing_span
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
        db.session.rollback()
        return jsonify({'error': str(e)}), 400

# Seeding Data
def seed_data():
    with app.app_context():
        # Only seed if Product table is empty
        if Product.query.first() is None:

            # Add aircraft models
            aircraft_products = [
                Product(
                    name="F-16 Fighting Falcon Model",
                    description="Highly detailed F-16 Fighting Falcon scale model. Perfect for collectors and aviation enthusiasts.",
                    price=89.99,
                    image_url="https://d7z22c0gz59ng.cloudfront.net/japan_contents/img/usr/item/6/60315/60315_1.jpg",
                    country="USA",
                    year=1978,
                    length=15.06,
                    width=4.88,
                    wing_span=9.96
                ),
                Product(
                    name="Boeing 747 Jumbo Jet Model",
                    description="Scale model of the iconic Boeing 747. Features realistic decals, landing gear, and display stand.",
                    price=149.99,
                    image_url="https://www.boeingstore.com/cdn/shop/products/6328f470f0a58e5f8a8330474c25695a.jpg?v=1638577458",
                    country="USA",
                    year=1969,
                    length=70.66,
                    width=19.41,
                    wing_span=64.44
                ),
                Product(
                    name="Airbus A380 Model",
                    description="Detailed Airbus A380 model with intricate wings and fuselage detailing. Perfect for aviation collectors.",
                    price=159.99,
                    image_url="https://m.media-amazon.com/images/I/51ySax1kszL._AC_SL1500_.jpg",
                    country="France",
                    year=2005,
                    length=72.7,
                    width=24.1,
                    wing_span=79.8
                ),
                Product(
                    name="Lockheed Martin F-22 Raptor",
                    description="The F-22 Raptor is a premier air-superiority fighter that combines stealth, speed, and incredible maneuverability. Its thrust-vectoring engines and angular fuselage allow it to execute extreme aerial maneuvers, while integrated avionics and sensor fusion give it unparalleled situational awareness. This model emphasizes the Raptor’s bold silhouette, aggressive wing design, and aerodynamic features, making it an impressive representation of one of the most dominant fighters ever built.",
                    price=79.50,
                    image_url="https://airmodels.net/3997-large_default/lockheed-f-22a-raptor.jpg",
                    country="USA",
                    year=1997,
                    length= 28,
                    width=8,
                    wing_span=21
                ),
                Product(
                    name="Chengdu J-20 Mighty Dragon",
                    description="The J-20 Mighty Dragon is China’s first fifth-generation stealth fighter, designed for long-range air dominance and high-speed interception. Its elongated fuselage, canard-delta wings, and stealthy contours allow it to evade detection while maintaining aerodynamic efficiency. This model showcases the aircraft’s sleek lines, futuristic form, and cutting-edge design, offering a sense of the power and innovation behind this next-generation fighter.",
                    price=49.99,
                    image_url="https://passiondiecast.com/54759-large_default/chengdu-j-20-mighty-dragon-plaaf-china-air-force-1100-air-force-1-af1-0063a.jpg",
                    country="China",
                    year=2011,
                    length=30,
                    width=8,
                    wing_span=20
                ),
                Product(
                    name="Lockheed SR-71 Blackbird Model",
                    description="Scale model of the iconic SR-71 Blackbird spy plane, featuring sleek design and attention to detail.",
                    price=129.99,
                    image_url="https://revell.com/cdn/shop/files/462835_1800x.webp?v=1754572901",
                    country="USA",
                    year=1964,
                    length=32.74,
                    width=3.1,
                    wing_span=16.94
                ),
                Product(
                    name="Eurofighter Typhoon Model",
                    description="Detailed Eurofighter Typhoon scale model, perfect for collectors and military aviation fans.",
                    price=99.99,
                    image_url="https://m.media-amazon.com/images/I/510Zf11LzFL._AC_UF894,1000_QL80_.jpg",
                    country="Europe",
                    year=2003,
                    length=15.96,
                    width=4.95,
                    wing_span=10.95
                ),
                Product(
                    name="Sukhoi Su-57 Model",
                    description="High-quality Sukhoi Su-57 stealth fighter model with realistic details and display stand.",
                    price=119.99,
                    image_url="https://m.media-amazon.com/images/I/61vDN3aASVL.jpg",
                    country="Russia",
                    year=2010,
                    length=19.0,
                    width=4.74,
                    wing_span=14.0
                ),
                Product(
                    name="Mikoyan MiG-29 Model",
                    description="Detailed Mikoyan MiG-29 fighter jet model with movable parts and accurate paintwork.",
                    price=89.50,
                    image_url="https://images.unsplash.com/photo-1576502200916-3e29aa509b55?q=80&w=1000&auto=format&fit=crop",
                    country="Russia",
                    year=1983,
                    length=17.32,
                    width=3.76,
                    wing_span=11.36
                ),
                Product(
                    name="Concorde Supersonic Jet Model",
                    description="Classic Concorde supersonic jet model with elegant design and detailed landing gear.",
                    price=139.99,
                    image_url="https://images.unsplash.com/photo-1596495597889-7ec6b8d7c7f3?q=80&w=1000&auto=format&fit=crop",
                    country="UK/France",
                    year=1969,
                    length=61.66,
                    width=2.87,
                    wing_span=25.6
                )
            ]

            try:
                db.session.add_all(aircraft_products)
                db.session.commit()
                print("Database seeded with 10 aircraft models!")
            except Exception as e:
                db.session.rollback()
                print("Error seeding database:", e)


if __name__ == '__main__':
    with app.app_context():
        db.create_all()  # Ensure table has all columns
        seed_data()
    app.run(debug=True, port=5000)
