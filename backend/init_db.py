import os
from database import engine, SessionLocal
import models

# Create tables
models.Base.metadata.drop_all(bind=engine)
models.Base.metadata.create_all(bind=engine)

db = SessionLocal()

properties_data = [
    # Bangalore - Rent
    {"title": "Cozy 2BHK Flat in Koramangala", "description": "Well-furnished flat ideal for small families.", "city": "Bangalore", "transaction_type": "rent", "property_type": "flat", "price": 35000, "image_url": "https://images.unsplash.com/photo-1522708323590-d24dbb6b0267?w=500&h=300&fit=crop"},
    {"title": "Luxury 3BHK Apartment in Indiranagar", "description": "Premium living space with great amenities.", "city": "Bangalore", "transaction_type": "rent", "property_type": "flat", "price": 60000, "image_url": "https://images.unsplash.com/photo-1502672260266-1c1e52b154ce?w=500&h=300&fit=crop"},
    {"title": "Spacious Independent House in HSR Layout", "description": "Beautiful independent house with a small garden.", "city": "Bangalore", "transaction_type": "rent", "property_type": "house", "price": 55000, "image_url": "https://images.unsplash.com/photo-1600596542815-ffad4c1539a9?w=500&h=300&fit=crop"},
    # Bangalore - Buy
    {"title": "Modern 3BHK Flat in Whitefield", "description": "Newly constructed flat near IT park.", "city": "Bangalore", "transaction_type": "buy", "property_type": "flat", "price": 12000000, "image_url": "https://images.unsplash.com/photo-1512917774080-9991f1c4c750?w=500&h=300&fit=crop"},
    {"title": "Luxury Villa in Sarjapur", "description": "4BHK luxury villa with private pool.", "city": "Bangalore", "transaction_type": "buy", "property_type": "house", "price": 35000000, "image_url": "https://images.unsplash.com/photo-1600585154340-be6161a56a0c?w=500&h=300&fit=crop"},
    {"title": "Affordable 2BHK Flat in Electronic City", "description": "Great for first-time buyers.", "city": "Bangalore", "transaction_type": "buy", "property_type": "flat", "price": 5000000, "image_url": "https://images.unsplash.com/photo-1493809842364-78817add7ffb?w=500&h=300&fit=crop"},
    {"title": "Premium House in Jayanagar", "description": "Traditional design with modern amenities.", "city": "Bangalore", "transaction_type": "buy", "property_type": "house", "price": 28000000, "image_url": "https://images.unsplash.com/photo-1580587771525-78b9dba3b914?w=500&h=300&fit=crop"},
    {"title": "Studio Apartment in Bellandur", "description": "Perfect for bachelors working in nearby tech parks.", "city": "Bangalore", "transaction_type": "buy", "property_type": "flat", "price": 3000000, "image_url": "https://images.unsplash.com/photo-1536376072261-38c75010e6c9?w=500&h=300&fit=crop"},
    {"title": "Elegant 4BHK House in JP Nagar", "description": "Spacious family house.", "city": "Bangalore", "transaction_type": "buy", "property_type": "house", "price": 22000000, "image_url": "https://images.unsplash.com/photo-1510798831971-661eb04b3739?w=500&h=300&fit=crop"},
    {"title": "Penthouse in Malleshwaram", "description": "Luxurious penthouse with city view.", "city": "Bangalore", "transaction_type": "buy", "property_type": "flat", "price": 45000000, "image_url": "https://images.unsplash.com/photo-1560448204-e02f11c3d0e2?w=500&h=300&fit=crop"},

    # Mumbai - Rent
    {"title": "Sea-facing 2BHK in Bandra", "description": "Stunning views of the Arabian sea.", "city": "Mumbai", "transaction_type": "rent", "property_type": "flat", "price": 85000, "image_url": "https://images.unsplash.com/photo-1499955085172-a104c9463ece?w=500&h=300&fit=crop"},
    {"title": "Compact 1BHK in Andheri", "description": "Close to metro and local transport.", "city": "Mumbai", "transaction_type": "rent", "property_type": "flat", "price": 30000, "image_url": "https://images.unsplash.com/photo-1522771731535-61df28074900?w=500&h=300&fit=crop"},
    {"title": "Bungalow in Juhu", "description": "Spacious living for a large family.", "city": "Mumbai", "transaction_type": "rent", "property_type": "house", "price": 250000, "image_url": "https://images.unsplash.com/photo-1600607686527-6fb886090705?w=500&h=300&fit=crop"},
    # Mumbai - Buy
    {"title": "Premium 3BHK Flat in Powai", "description": "Overlooking the Powai lake.", "city": "Mumbai", "transaction_type": "buy", "property_type": "flat", "price": 25000000, "image_url": "https://images.unsplash.com/photo-1545324418-cc1a3fa10c00?w=500&h=300&fit=crop"},
    {"title": "Luxury Duplex in Worli", "description": "High-end living in South Mumbai.", "city": "Mumbai", "transaction_type": "buy", "property_type": "flat", "price": 80000000, "image_url": "https://images.unsplash.com/photo-1600566753190-17f0baa2a6c3?w=500&h=300&fit=crop"},
    {"title": "Cozy House in Borivali", "description": "Quiet neighborhood with good connectivity.", "city": "Mumbai", "transaction_type": "buy", "property_type": "house", "price": 18000000, "image_url": "https://images.unsplash.com/photo-1564013799919-ab600027ffc6?w=500&h=300&fit=crop"},
    {"title": "Studio Flat in Goregaon", "description": "Affordable investment near corporate hub.", "city": "Mumbai", "transaction_type": "buy", "property_type": "flat", "price": 8500000, "image_url": "https://images.unsplash.com/photo-1554995207-c18c203602cb?w=500&h=300&fit=crop"},
    {"title": "Lavish Villa in Malad", "description": "Independent villa with premium finishes.", "city": "Mumbai", "transaction_type": "buy", "property_type": "house", "price": 45000000, "image_url": "https://images.unsplash.com/photo-1512915922686-57c11dde9b6b?w=500&h=300&fit=crop"},
    {"title": "2BHK Flat in Navi Mumbai", "description": "Well-planned infrastructure and greenery.", "city": "Mumbai", "transaction_type": "buy", "property_type": "flat", "price": 9500000, "image_url": "https://images.unsplash.com/photo-1484154218962-a197022b5858?w=500&h=300&fit=crop"},
    {"title": "Heritage House in Colaba", "description": "Classic architecture in the heart of the city.", "city": "Mumbai", "transaction_type": "buy", "property_type": "house", "price": 120000000, "image_url": "https://images.unsplash.com/photo-1574362848149-11496d93a7c7?w=500&h=300&fit=crop"},
]

for p_data in properties_data:
    db_property = models.Property(**p_data)
    db.add(db_property)

db.commit()
db.close()

print("Database initialized with mock data!")
