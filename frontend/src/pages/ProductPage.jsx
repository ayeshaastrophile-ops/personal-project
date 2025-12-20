import React, { useEffect, useState } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { getProduct, placeOrder } from '../api';
import './ProductPage.css';

const ProductPage = () => {
    const { id } = useParams();
    const navigate = useNavigate();
    const [product, setProduct] = useState(null);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);

    // Order Modal State
    const [showModal, setShowModal] = useState(false);
    const [orderData, setOrderData] = useState({
        customer_name: '',
        customer_email: '',
        customer_address: ''
    });
    const [orderStatus, setOrderStatus] = useState(null); // 'submitting', 'success', 'error'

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

    const handleOrderChange = (e) => {
        setOrderData({
            ...orderData,
            [e.target.name]: e.target.value
        });
    };

    const handleOrderSubmit = (e) => {
        e.preventDefault();
        setOrderStatus('submitting');

        placeOrder({
            product_id: product.id,
            ...orderData
        })
            .then(() => {
                setOrderStatus('success');
                setTimeout(() => {
                    setShowModal(false);
                    setOrderStatus(null);
                    setOrderData({ customer_name: '', customer_email: '', customer_address: '' });
                    alert('Order placed successfully!');
                }, 2000);
            })
            .catch(err => {
                setOrderStatus('error');
                alert('Failed to place order: ' + err.message);
            });
    };

    if (loading) return <div className="loading-container">Loading details...</div>;
    if (error) return <div className="error-container">{error}</div>;
    if (!product) return <div className="error-container">Product not found</div>;

    return (
        <div className="product-page-container">
            <div className="container">
                <button className="back-btn" onClick={() => navigate('/shop')}>&larr; Back to Hangar</button>

                <div className="product-detail-grid">
                    <div className="product-image-section">
                        <img src={product.image_url} alt={product.name} />
                    </div>

                    <div className="product-info-section">
                        <h1>{product.name}</h1>
                        <p className="price">${product.price.toFixed(2)}</p>

                        <div className="specs-grid">
                            <div className="spec-item">
                                <span className="label">Country</span>
                                <span className="value">{product.country}</span>
                            </div>
                            <div className="spec-item">
                                <span className="label">Year</span>
                                <span className="value">{product.year}</span>
                            </div>
                            <div className="spec-item">
                                <span className="label">Wingspan</span>
                                <span className="value">{product.wing_span}m</span>
                            </div>
                            <div className="spec-item">
                                <span className="label">Length</span>
                                <span className="value">{product.length}m</span>
                            </div>
                        </div>

                        <div className="description">
                            <h3>About this Model</h3>
                            <p>{product.description}</p>
                        </div>

                        <button className="btn btn-primary buy-btn" onClick={() => setShowModal(true)}>
                            Order This Model
                        </button>
                    </div>
                </div>
            </div>

            {/* Order Modal */}
            {showModal && (
                <div className="modal-overlay">
                    <div className="modal-content">
                        <button className="close-btn" onClick={() => setShowModal(false)}>&times;</button>
                        <h2>Secure Your Order</h2>
                        <p className="modal-subtitle">Order for: {product.name}</p>

                        {orderStatus === 'success' ? (
                            <div className="success-message">
                                <h3>Order Confirmed! ✈️</h3>
                                <p>Thank you for shopping with AeroModell.</p>
                                <p style={{ marginTop: '10px', fontSize: '0.9rem', color: '#94a3b8' }}>
                                    Your invoice is downloading automatically. <br />
                                    We also sent a copy to your email.
                                </p>
                            </div>
                        ) : (
                            <form onSubmit={handleOrderSubmit}>
                                <div className="form-group">
                                    <label>Full Name</label>
                                    <input
                                        type="text"
                                        name="customer_name"
                                        value={orderData.customer_name}
                                        onChange={handleOrderChange}
                                        required
                                    />
                                </div>
                                <div className="form-group">
                                    <label>Email Address</label>
                                    <input
                                        type="email"
                                        name="customer_email"
                                        value={orderData.customer_email}
                                        onChange={handleOrderChange}
                                        required
                                    />
                                </div>
                                <div className="form-group">
                                    <label>Shipping Address</label>
                                    <textarea
                                        name="customer_address"
                                        value={orderData.customer_address}
                                        onChange={handleOrderChange}
                                        rows="3"
                                        required
                                    ></textarea>
                                </div>
                                <button
                                    type="submit"
                                    className="btn btn-primary full-width"
                                    disabled={orderStatus === 'submitting'}
                                >
                                    {orderStatus === 'submitting' ? 'Processing...' : 'Confirm Order'}
                                </button>
                            </form>
                        )}
                    </div>
                </div>
            )}
        </div>
    );
};

export default ProductPage;
