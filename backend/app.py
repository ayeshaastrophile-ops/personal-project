from flask import Flask, jsonify, request, send_file
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
import os
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.application import MIMEApplication
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib import colors

app = Flask(__name__)
CORS(app)

# Database Config
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(BASE_DIR, 'products.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# --- Configuration for Email ---
# NOTE: For this to work, you need to set these environment variables or replace with real credentials.
# For Gmail, you might need an App Password if 2FA is on.
SMTP_SERVER = 'smtp.gmail.com'
SMTP_PORT = 587
SMTP_USERNAME = 'umairhunter13@gmail.com'
SMTP_PASSWORD = 'uhopbycvdhhllbkh'

# Ensure invoices directory exists
INVOICE_DIR = os.path.join(BASE_DIR, 'invoices')
os.makedirs(INVOICE_DIR, exist_ok=True)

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
    # Relationship to access product details easily
    product = db.relationship('Product', backref='orders')

    def to_dict(self):
        return {
            'id': self.id,
            'product_id': self.product_id,
            'customer_name': self.customer_name,
            'customer_address': self.customer_address,
            'customer_email': self.customer_email
        }

# --- Helper Functions ---

def generate_invoice_pdf(order):
    """Generates a PDF invoice for the given order."""
    filename = f"invoice_{order.id}.pdf"
    filepath = os.path.join(INVOICE_DIR, filename)

    c = canvas.Canvas(filepath, pagesize=letter)
    width, height = letter

    # Header
    c.setFont("Helvetica-Bold", 24)
    c.drawString(50, height - 50, "AeroModell - Invoice")
    
    c.setFont("Helvetica", 12)
    c.drawString(50, height - 80, f"Order ID: #{order.id}")
    c.drawString(400, height - 80, "Date: 2025-12-20") # In a real app, use dynamic date

    # Customer Details
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, height - 120, "Bill To:")
    c.setFont("Helvetica", 12)
    c.drawString(50, height - 140, order.customer_name)
    c.drawString(50, height - 155, order.customer_email)
    
    # Handle multi-line address
    y_ptr = height - 170
    for line in order.customer_address.split('\n'):
        c.drawString(50, y_ptr, line)
        y_ptr -= 15

    # Table Header
    y_ptr -= 40
    c.setLineWidth(1)
    c.line(50, y_ptr, 550, y_ptr)
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y_ptr + 5, "Product")
    c.drawString(450, y_ptr + 5, "Price")
    
    # Product Details
    product = Product.query.get(order.product_id)
    price = product.price if product else 0.0
    name = product.name if product else "Unknown Product"

    y_ptr -= 30
    c.setFont("Helvetica", 12)
    c.drawString(50, y_ptr, name)
    c.drawString(450, y_ptr, f"${price:.2f}")

    # Total
    y_ptr -= 40
    c.line(50, y_ptr, 550, y_ptr)
    c.setFont("Helvetica-Bold", 14)
    c.drawString(350, y_ptr - 20, "Total:")
    c.drawString(450, y_ptr - 20, f"${price:.2f}")

    # Footer
    c.setFont("Helvetica-Oblique", 10)
    c.drawString(50, 50, "Thank you for shopping with AeroModell. Fly high!")
    
    c.save()
    return filepath

def send_invoice_email(order, pdf_path):
    """Sends the invoice PDF to the customer via email."""
    msg = MIMEMultipart()
    msg['Subject'] = f"AeroModell Invoice - Order #{order.id}"
    msg['From'] = SMTP_USERNAME
    msg['To'] = order.customer_email

    body = f"""
    Dear {order.customer_name},

    Thank you for your order! 
    
    Please find attached the invoice for your purchase of {order.product.name if order.product else 'your item'}.

    Safe travels,
    The AeroModell Team
    """
    msg.attach(MIMEText(body, 'plain'))

    # Attach PDF
    with open(pdf_path, "rb") as f:
        attach = MIMEApplication(f.read(), _subtype="pdf")
        attach.add_header('Content-Disposition', 'attachment', filename=os.path.basename(pdf_path))
        msg.attach(attach)

    try:
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(SMTP_USERNAME, SMTP_PASSWORD)
            server.send_message(msg)
        print(f"Email sent to {order.customer_email}")
        return True
    except Exception as e:
        print(f"Failed to send email: {e}")
        return False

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

        # Generate Invoice
        pdf_path = generate_invoice_pdf(new_order)

        # Send Email (Non-blocking ideally, but blocking for simplicity here)
        # Note: This will likely fail without real credentials, so catching errors is key
        email_sent = send_invoice_email(new_order, pdf_path)

        return jsonify({
            'message': 'Order placed successfully', 
            'order': new_order.to_dict(),
            'invoice_id': new_order.id, # Send ID back so frontend can request download
            'email_sent': email_sent
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400

@app.route('/api/orders/<int:id>/invoice', methods=['GET'])
def download_invoice(id):
    filename = f"invoice_{id}.pdf"
    filepath = os.path.join(INVOICE_DIR, filename)
    if os.path.exists(filepath):
        return send_file(filepath, as_attachment=True)
    else:
        return jsonify({'error': 'Invoice not found'}), 404

# Seeding Data (Keep existing seed_data function)
def seed_data():
    with app.app_context():
        if Product.query.first() is None:
            # Add aircraft models (Same data as before)
            aircraft_products = [
                Product(name="F-16 Fighting Falcon Model", description="A finely crafted F-16 Fighting Falcon scale model featuring accurate proportions, sharp aerodynamic lines, and realistic detailing. The model reflects the aircraft’s lightweight design and iconic bubble canopy, making it a classic addition for military aviation enthusiasts.", price=89.99, image_url="https://d7z22c0gz59ng.cloudfront.net/japan_contents/img/usr/item/6/60315/60315_1.jpg", country="USA", year=1978, length=0.21, width=0.06, wing_span=0.14),
                Product(name="Boeing 747 Jumbo Jet Model", description="This Boeing 747 scale model captures the unmistakable hump-backed profile of the world’s most iconic wide-body airliner. Featuring detailed wings, engines, and landing gear, it represents the engineering milestone that defined long-haul commercial aviation.", price=149.99, image_url="https://www.boeingstore.com/cdn/shop/products/6328f470f0a58e5f8a8330474c25695a.jpg?v=1638577458", country="USA", year=1969, length=0.71, width=0.19, wing_span=0.64),
                Product(name="Airbus A380 Model", description="A highly detailed Airbus A380 scale model showcasing the world’s largest passenger aircraft. The model highlights its double-deck fuselage, massive wingspan, and four-engine configuration, reflecting the grandeur and innovation of modern commercial aviation.", price=159.99, image_url="https://m.media-amazon.com/images/I/51ySax1kszL._AC_SL1500_.jpg", country="France", year=2005, length=0.73, width=0.24, wing_span=0.80),
                Product(name="Lockheed Martin F-22 Raptor Model", description="This F-22 Raptor scale model emphasizes stealth-focused geometry, aggressive wing angles, and a powerful stance. Carefully proportioned to reflect its air-superiority role, the model captures the futuristic design and dominance of one of the most advanced fighters ever produced.", price=79.50, image_url="https://airmodels.net/3997-large_default/lockheed-f-22a-raptor.jpg", country="USA", year=1997, length=0.26, width=0.07, wing_span=0.19),
                Product(name="Chengdu J-20 Mighty Dragon Model", description="A sleek scale model of China’s fifth-generation stealth fighter, featuring its elongated fuselage, sharp nose profile, and distinctive canard-delta wing configuration. The design highlights modern stealth aesthetics and long-range combat capability.", price=49.99, image_url="https://passiondiecast.com/54759-large_default/chengdu-j-20-mighty-dragon-plaaf-china-air-force-1100-air-force-1-af1-0063a.jpg", country="China", year=2011, length=0.28, width=0.07, wing_span=0.19),
                Product(name="Lockheed SR-71 Blackbird Model", description="This SR-71 Blackbird scale model captures the aircraft’s unmistakable long fuselage and razor-sharp delta wings. The sleek, minimalistic design reflects its record-breaking speed and high-altitude reconnaissance role, making it a striking and historic aviation model.", price=129.99, image_url="https://revell.com/cdn/shop/files/462835_1800x.webp?v=1754572901", country="USA", year=1964, length=0.45, width=0.04, wing_span=0.24),
                Product(name="Eurofighter Typhoon Model", description="A detailed Eurofighter Typhoon scale model featuring its signature canard-delta wing layout and streamlined fuselage. The model reflects agility-focused design and modern European fighter engineering, with balanced proportions and crisp detailing.", price=99.99, image_url="https://m.media-amazon.com/images/I/510Zf11LzFL._AC_UF894,1000_QL80_.jpg", country="Europe", year=2003, length=0.23, width=0.07, wing_span=0.16),
                Product(name="Sukhoi Su-57 Model", description="This Sukhoi Su-57 scale model showcases broad wings, angular stealth shaping, and an aggressive stance. The proportions emphasize maneuverability and power, reflecting Russia’s approach to fifth-generation fighter design.", price=119.99, image_url="https://m.media-amazon.com/images/I/61vDN3aASVL.jpg", country="Russia", year=2010, length=0.28, width=0.08, wing_span=0.20),
                Product(name="Mikoyan MiG-29 Model", description="A classic MiG-29 scale model featuring twin-engine proportions, swept wings, and a compact, muscular fuselage. The model reflects the aircraft’s agility and Cold-War-era design philosophy with accurate shape and detailing.", price=89.50, image_url="https://m.media-amazon.com/images/I/61OYCOB6XbL.jpg", country="Russia", year=1983, length=0.24, width=0.06, wing_span=0.16),
                Product(name="Concorde Supersonic Jet Model", description="An elegant Concorde scale model highlighting its slender fuselage, delta wings, and droop-nose design. The model reflects the sophistication and speed of supersonic passenger travel, capturing one of aviation’s most iconic aircraft.", price=139.99, image_url="https://m.media-amazon.com/images/I/51RXN2bnSXL.jpg", country="UK/France", year=1969, length=0.62, width=0.03, wing_span=0.26)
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
