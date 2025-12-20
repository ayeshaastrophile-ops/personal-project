import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { getProducts } from '../api';
import './ShopPage.css';

const ShopPage = () => {
    const [products, setProducts] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);

    useEffect(() => {
        getProducts()
            .then(data => {
                setProducts(data);
                setLoading(false);
            })
            .catch(err => {
                setError(err.message);
                setLoading(false);
            });
    }, []);

    if (loading) return <div className="loading-container">Loading fleet...</div>;
    if (error) return <div className="error-container">Error: {error}</div>;

    return (
        <div className="shop-page">
            <header className="shop-header">
                <div className="container">
                    <h1 className="section-title">The Hangar</h1>
                    <p className="lead-text">Browse our exclusive collection of aircraft models.</p>
                </div>
            </header>

            <div className="container shop-container">
                <div className="product-grid">
                    {products.map(product => (
                        <Link to={`/product/${product.id}`} key={product.id} className="product-card">
                            <div className="card-image-container">
                                <img src={product.image_url} alt={product.name} />
                            </div>
                            <div className="card-details">
                                <h3>{product.name}</h3>
                                <div className="card-meta">
                                    <span>{product.country}</span> | <span>{product.year}</span>
                                </div>
                                <p className="price">${product.price.toFixed(2)}</p>
                                <button className="btn btn-sm">View Details</button>
                            </div>
                        </Link>
                    ))}
                </div>
            </div>
        </div>
    );
};

export default ShopPage;
