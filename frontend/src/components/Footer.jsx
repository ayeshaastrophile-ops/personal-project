import React from 'react';
import './Footer.css';

const Footer = () => {
    return (
        <footer className="footer">
            <div className="container footer-container">
                <div className="footer-section">
                    <h3>AeroModell</h3>
                    <p>Elevating your collection with high-fidelity aircraft models and exceptional service.</p>
                </div>
                <div className="footer-section">
                    <h4>Quick Links</h4>
                    <ul>
                        <li><a href="/">Home</a></li>
                        <li><a href="/shop">Models</a></li>
                        <li><a href="/about">About Us</a></li>
                        <li><a href="/contact">Contact</a></li>
                    </ul>
                </div>
                <div className="footer-section">
                    <h4>Connect</h4>
                    <p>concierge@aeromodell.com</p>
                    <div className="social-icons">
                        <span>IG</span>
                        <span>FB</span>
                        <span>TW</span>
                    </div>
                </div>
            </div>
            <div className="footer-bottom">
                <p>&copy; {new Date().getFullYear()} AeroModell. All rights reserved.</p>
            </div>
        </footer>
    );
};

export default Footer;
