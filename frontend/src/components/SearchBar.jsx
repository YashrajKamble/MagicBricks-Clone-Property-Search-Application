import React, { useState } from 'react';

function SearchBar({ filters, onSearch }) {
  const [localFilters, setLocalFilters] = useState(filters);

  const handleChange = (e) => {
    const { name, value } = e.target;
    setLocalFilters(prev => ({
      ...prev,
      [name]: value
    }));
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    onSearch(localFilters);
  };

  return (
    <form className="search-container" onSubmit={handleSubmit}>
      <div className="search-field">
        <label>Looking to</label>
        <select name="transaction_type" value={localFilters.transaction_type} onChange={handleChange}>
          <option value="buy">Buy</option>
          <option value="rent">Rent</option>
        </select>
      </div>

      <div className="search-field">
        <label>City</label>
        <select name="city" value={localFilters.city} onChange={handleChange}>
          <option value="">All Cities</option>
          <option value="Bangalore">Bangalore</option>
          <option value="Mumbai">Mumbai</option>
        </select>
      </div>

      <div className="search-field">
        <label>Property Type</label>
        <select name="property_type" value={localFilters.property_type} onChange={handleChange}>
          <option value="">Any</option>
          <option value="flat">Flat</option>
          <option value="house">House</option>
        </select>
      </div>

      <div className="search-field">
        <label>Max Budget</label>
        <select name="max_price" value={localFilters.max_price} onChange={handleChange}>
          <option value="">Any Budget</option>
          {localFilters.transaction_type === 'rent' ? (
            <>
              <option value="30000">Up to ₹ 30K</option>
              <option value="50000">Up to ₹ 50K</option>
              <option value="100000">Up to ₹ 1 Lac</option>
              <option value="300000">Up to ₹ 3 Lacs</option>
            </>
          ) : (
            <>
              <option value="5000000">Up to ₹ 50 Lacs</option>
              <option value="10000000">Up to ₹ 1 Crore</option>
              <option value="30000000">Up to ₹ 3 Crores</option>
              <option value="50000000">Up to ₹ 5 Crores</option>
              <option value="100000000">Up to ₹ 10 Crores</option>
            </>
          )}
        </select>
      </div>

      <button type="submit" className="btn-primary">Search</button>
    </form>
  );
}

export default SearchBar;
