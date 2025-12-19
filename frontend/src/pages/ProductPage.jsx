import React, { useEffect, useState } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { getProduct, placeOrder } from '../api';

const ProductPage = () => {
    const { id } = useParams();
    const navigate = useNavigate();
    const [product, setProduct] = useState(null);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);
    const [orderSuccess, setOrderSuccess] = useState(false);

    // Form State
    const [formData, setFormData] = useState({
        customer_name: '',
        customer_email: '',
        customer_address: ''
    });

    useEffect(() => {
        getProduct(id)
            .then(data => {
                setProduct(data);
                setLoading(false);
            })
            .catch(err => {
                setError(err.message);
                setLoading(false);
            });
    }, [id]);

    const handleInputChange = (e) => {
        const { name, value } = e.target;
        setFormData(prev => ({ ...prev, [name]: value }));
    };

    const handleSubmit = async (e) => {
        e.preventDefault();
        try {
            await placeOrder({
                product_id: parseInt(id),
                ...formData
            });
            setOrderSuccess(true);
            setTimeout(() => setOrderSuccess(false), 5000);
            setFormData({ customer_name: '', customer_email: '', customer_address: '' });
        } catch (err) {
            alert('Failed to place order: ' + err.message);
        }
    };

    if (loading) return <div className="loading">Loading details...</div>;
    if (error) return <div className="error">{error}</div>;
    if (!product) return <div>Product not found</div>;

    return (
        <div className="product-page">
            <button className="back-btn" onClick={() => navigate('/')}>&larr; Back to Shop</button>

            <div className="product-layout">
                <div className="product-image">
                    <img src={product.image_url} alt={product.name} />
                </div>

                <div className="product-info">
                    <h1>{product.name}</h1>
                    <p className="price-tag">${product.price.toFixed(2)}</p>
                    <p className="description">{product.description}</p>

                    <div className="aircraft-details">
                        <h3>Aircraft Details</h3>
                        <ul>
                            <li><strong>Country:</strong> {product.country}</li>
                            <li><strong>Year:</strong> {product.year}</li>
                            <li><strong>Length:</strong> {product.length} m</li>
                            <li><strong>Width:</strong> {product.width} m</li>
                            <li><strong>Wing Span:</strong> {product.wing_span} m</li>
                        </ul>
                    </div>

                    <div className="order-section">
                        <h2>Order Now</h2>
                        {orderSuccess ? (
                            <div className="success-message">
                                <h3>Thank you!</h3>
                                <p>Your order has been placed successfully.</p>
                            </div>
                        ) : (
                            <form onSubmit={handleSubmit} className="order-form">
                                <div className="form-group">
                                    <label>Full Name</label>
                                    <input
                                        type="text"
                                        name="customer_name"
                                        required
                                        value={formData.customer_name}
                                        onChange={handleInputChange}
                                        placeholder="John Doe"
                                    />
                                </div>
                                <div className="form-group">
                                    <label>Email</label>
                                    <input
                                        type="email"
                                        name="customer_email"
                                        required
                                        value={formData.customer_email}
                                        onChange={handleInputChange}
                                        placeholder="john@example.com"
                                    />
                                </div>
                                <div className="form-group">
                                    <label>Address</label>
                                    <textarea
                                        name="customer_address"
                                        required
                                        value={formData.customer_address}
                                        onChange={handleInputChange}
                                        placeholder="123 Main St, City..."
                                    />
                                </div>
                                <button type="submit" className="cta-button">Place Order</button>
                            </form>
                        )}
                    </div>
                </div>
            </div>
        </div>
    );
};

export default ProductPage;
