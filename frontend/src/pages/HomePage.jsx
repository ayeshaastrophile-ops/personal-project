import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { getProducts } from '../api';

const HomePage = () => {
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

    if (loading) return <div className="loading">Loading products...</div>;
    if (error) return <div className="error">{error}</div>;

    return (
        <div className="home-page">
            <header className="hero">
                <h1>Featured Collection</h1>
                <p>Discover our range of premium products.</p>
            </header>
            <div className="product-grid">
                {products.map(product => (
                    <Link to={`/product/${product.id}`} key={product.id} className="product-card">
                        <div className="image-container">
                            <img src={product.image_url} alt={product.name} />
                        </div>
                        <div className="card-content">
                            <h3>{product.name}</h3>
                            <p className="price">${product.price.toFixed(2)}</p>
                        </div>
                    </Link>
                ))}
            </div>
        </div>
    );
};

export default HomePage;
