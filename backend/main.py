from fastapi import FastAPI, Depends, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List, Optional

import models, schemas, database

app = FastAPI(title="Property Search API")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, replace with specific frontend origin
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/properties", response_model=List[schemas.Property])
def read_properties(
    city: Optional[str] = None,
    transaction_type: Optional[str] = None,
    property_type: Optional[str] = None,
    max_price: Optional[int] = None,
    db: Session = Depends(database.get_db)
):
    query = db.query(models.Property)
    
    if city:
        query = query.filter(models.Property.city == city)
    if transaction_type:
        query = query.filter(models.Property.transaction_type == transaction_type)
    if property_type:
        query = query.filter(models.Property.property_type == property_type)
    if max_price is not None:
        query = query.filter(models.Property.price <= max_price)
        
    properties = query.all()
    return properties
