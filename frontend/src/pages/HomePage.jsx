import React from 'react';
import './HomePage.css';

const HomePage = () => {
    return (
        <div className="home-page">
            {/* Hero Section */}
            <section className="hero">
                <div className="container hero-content">
                    <h1>Precision in Flight</h1>
                    <p>Discover our exclusive collection of high-fidelity aircraft models.</p>
                    <a href="/shop" className="btn btn-primary">Browse Hangar</a>
                    {/* Decorative element */}
                    <div className="hero-decoration"></div>
                </div>
            </section>

            {/* Featured Section */}
            <section className="featured-section">
                <div className="container">
                    <h2 className="section-title">Fleet Categories</h2>
                    <div className="collection-grid">
                        <div className="collection-card">
                            <div className="card-image aviation-commercial"></div>
                            <div className="card-overlay">
                                <h3>Commercial Giants</h3>
                                <p>Icons of air travel</p>
                            </div>
                        </div>
                        <div className="collection-card">
                            <div className="card-image aviation-military"></div>
                            <div className="card-overlay">
                                <h3>Military Legends</h3>
                                <p>Power and precision</p>
                            </div>
                        </div>
                        <div className="collection-card">
                            <div className="card-image aviation-vintage"></div>
                            <div className="card-overlay">
                                <h3>Vintage Classics</h3>
                                <p>Golden age of aviation</p>
                            </div>
                        </div>
                    </div>
                </div>
            </section>

            {/* Why Choose Us */}
            <section className="why-choose-us">
                <div className="container">
                    <h2 className="section-title">Why AeroModell</h2>
                    <div className="features-grid">
                        <div className="feature-item">
                            <div className="feature-icon">✈️</div>
                            <h3>Scale Accuracy</h3>
                            <p>Perfectly replicated proportions from original blueprints.</p>
                        </div>
                        <div className="feature-item">
                            <div className="feature-icon">🛠️</div>
                            <h3>Die-Cast Construction</h3>
                            <p>Premium metal models with durable finishes.</p>
                        </div>
                        <div className="feature-item">
                            <div className="feature-icon">🔍</div>
                            <h3>Detailed Cockpits</h3>
                            <p>Intricate interiors visible through crystal-clear canopies.</p>
                        </div>
                    </div>
                </div>
            </section>
        </div>
    );
};

export default HomePage;
