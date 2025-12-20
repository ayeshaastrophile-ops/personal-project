import React from 'react';
import './AboutUsPage.css';

const AboutUsPage = () => {
    return (
        <div className="about-page">
            <header className="about-header">
                <div className="container">
                    <h1 className="section-title">Our Story</h1>
                    <p className="lead-text">Celebrating the history of aviation through exquisite craftmanship.</p>
                </div>
            </header>

            <section className="mission-section">
                <div className="container">
                    <div className="mission-content">
                        <div className="mission-text">
                            <h2>Our Mission</h2>
                            <p>
                                At AeroModell, we are aviation enthusiasts first and retailers second. We understand
                                the thrill of seeing a legendary aircraft up close. Our mission is to capture that
                                excitement in miniature form, offering collectors and hobbyists the highest quality
                                scale models available.
                            </p>
                            <p>
                                From the dawn of flight to the latest 5th-generation fighters, we curate products
                                that honor the engineering marvels of the skies.
                            </p>
                        </div>
                        <div className="mission-image">
                            {/* Placeholder for mission image */}
                        </div>
                    </div>
                </div>
            </section>

            <section className="team-section">
                <div className="container">
                    <h2 className="section-title">The Flight Crew</h2>
                    <div className="team-grid">
                        <div className="team-member">
                            <div className="member-image img-1"></div>
                            <h3>Canopus</h3>
                            <p>Chief Pilot (CEO)</p>
                        </div>
                        <div className="team-member">
                            <div className="member-image img-2"></div>
                            <h3>Canopus</h3>
                            <p>Aviation Historian</p>
                        </div>
                        <div className="team-member">
                            <div className="member-image img-3"></div>
                            <h3>Canopus</h3>
                            <p>Product Specialist</p>
                        </div>
                    </div>
                </div>
            </section>
        </div>
    );
};

export default AboutUsPage;
