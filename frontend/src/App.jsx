import React, { useState, useEffect } from 'react';
import axios from 'axios';
import SearchBar from './components/SearchBar';
import PropertyCard from './components/PropertyCard';
import './index.css';

const API_URL = 'http://localhost:8000';

function App() {
  const [properties, setProperties] = useState([]);
  const [loading, setLoading] = useState(false);
  const [filters, setFilters] = useState({
    city: '',
    transaction_type: 'buy',
    property_type: '',
    max_price: ''
  });

  const fetchProperties = async () => {
    setLoading(true);
    try {
      // Build query string
      const params = new URLSearchParams();
      if (filters.city) params.append('city', filters.city);
      if (filters.transaction_type) params.append('transaction_type', filters.transaction_type);
      if (filters.property_type) params.append('property_type', filters.property_type);
      if (filters.max_price) params.append('max_price', filters.max_price);

      const response = await axios.get(`${API_URL}/properties?${params.toString()}`);
      setProperties(response.data);
    } catch (error) {
      console.error('Error fetching properties:', error);
    }
    setLoading(false);
  };

  // Fetch whenever filters change
  useEffect(() => {
    fetchProperties();
  }, [filters]);

  const handleSearch = (newFilters) => {
    setFilters(newFilters);
  };

  return (
    <div className="app-container">
      <header className="header">
        <h1>Find Your Dream Property</h1>
        <p>Search premium homes and flats in Bangalore and Mumbai</p>
      </header>

      <SearchBar filters={filters} onSearch={handleSearch} />

      {loading ? (
        <div className="loading-state">
          <div className="spinner"></div>
          <p>Finding the best properties for you...</p>
        </div>
      ) : properties.length === 0 ? (
        <div className="empty-state">
          <h2>No properties found.</h2>
          <p>Try adjusting your search criteria.</p>
        </div>
      ) : (
        <div className="properties-grid">
          {properties.map((property) => (
            <PropertyCard key={property.id} property={property} />
          ))}
        </div>
      )}
    </div>
  );
}

export default App;
