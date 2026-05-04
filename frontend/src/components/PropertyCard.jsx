import React from 'react';
import { MapPin, Home, Building } from 'lucide-react';

function PropertyCard({ property }) {
  // Format price
  const formatPrice = (price) => {
    if (price >= 10000000) {
      return `₹ ${(price / 10000000).toFixed(2)} Cr`;
    } else if (price >= 100000) {
      return `₹ ${(price / 100000).toFixed(2)} Lac`;
    }
    return `₹ ${price.toLocaleString()}`;
  };

  return (
    <div className="property-card">
      <div className="card-image-container">
        <div className="badge">For {property.transaction_type}</div>
        <img src={property.image_url} alt={property.title} className="card-image" loading="lazy" />
      </div>
      
      <div className="card-content">
        <div className="card-price">{formatPrice(property.price)}{property.transaction_type === 'rent' ? '/mo' : ''}</div>
        <h3 className="card-title" title={property.title}>{property.title}</h3>
        
        <div className="card-location">
          <MapPin size={16} />
          <span>{property.city}</span>
        </div>
        
        <div className="card-footer">
          <div className="property-type">
            {property.property_type === 'house' ? <Home size={18} /> : <Building size={18} />}
            <span>{property.property_type}</span>
          </div>
        </div>
      </div>
    </div>
  );
}

export default PropertyCard;
