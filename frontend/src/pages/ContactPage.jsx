import React, { useState } from 'react';
import './ContactPage.css';

const ContactPage = () => {
    const [formData, setFormData] = useState({
        name: '',
        email: '',
        message: ''
    });

    const handleChange = (e) => {
        setFormData({
            ...formData,
            [e.target.name]: e.target.value
        });
    };

    const handleSubmit = (e) => {
        e.preventDefault();
        console.log('Form Submitted:', formData);
        alert('Thank you for contacting AeroModell! We will get back to you shortly.');
        setFormData({ name: '', email: '', message: '' });
    };

    return (
        <div className="contact-page">
            <header className="contact-header">
                <div className="container">
                    <h1 className="section-title">Contact Tower</h1>
                    <p className="lead-text">Ready to assist with your fleet acquisition.</p>
                </div>
            </header>

            <section className="contact-content">
                <div className="container">
                    <div className="contact-grid">
                        <div className="contact-info">
                            <div className="info-item">
                                <h3>Hangar Location</h3>
                                <p>123 Aviation Way</p>
                                <p>El Segundo, CA 90245</p>
                            </div>
                            <div className="info-item">
                                <h3>Radio Frequency</h3>
                                <p>concierge@aeromodell.com</p>
                            </div>
                            <div className="info-item">
                                <h3>Call Sign</h3>
                                <p>+1 (800) FLY-HIGH</p>
                            </div>
                        </div>

                        <div className="contact-form-container">
                            <form className="contact-form" onSubmit={handleSubmit}>
                                <div className="form-group">
                                    <label htmlFor="name">Pilot Name</label>
                                    <input
                                        type="text"
                                        id="name"
                                        name="name"
                                        value={formData.name}
                                        onChange={handleChange}
                                        required
                                        placeholder="Your Name"
                                    />
                                </div>
                                <div className="form-group">
                                    <label htmlFor="email">Email Address</label>
                                    <input
                                        type="email"
                                        id="email"
                                        name="email"
                                        value={formData.email}
                                        onChange={handleChange}
                                        required
                                        placeholder="Your Email"
                                    />
                                </div>
                                <div className="form-group">
                                    <label htmlFor="message">Transmission</label>
                                    <textarea
                                        id="message"
                                        name="message"
                                        value={formData.message}
                                        onChange={handleChange}
                                        required
                                        placeholder="How can we help your collection?"
                                        rows="5"
                                    ></textarea>
                                </div>
                                <button type="submit" className="btn btn-primary">Send Transmission</button>
                            </form>
                        </div>
                    </div>
                </div>
            </section>
        </div>
    );
};

export default ContactPage;
