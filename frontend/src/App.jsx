import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import HomePage from './pages/HomePage';
import ProductPage from './pages/ProductPage';

function App() {
  return (
    <Router>
      <div className="app-container">
        <nav className="navbar">
          <div className="logo">
            <a href="/">LuxeCart</a>
          </div>
        </nav>
        <main className="main-content">
          <Routes>
            <Route path="/" element={<HomePage />} />
            <Route path="/product/:id" element={<ProductPage />} />
          </Routes>
        </main>
        <footer className="footer">
          <p>&copy; 2024 LuxeCart. Premium Shopping Experience.</p>
        </footer>
      </div>
    </Router>
  );
}

export default App;
