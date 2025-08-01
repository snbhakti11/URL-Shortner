from fastapi import FastAPI, HTTPException, Depends
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from app.database import SessionLocal, engine
import app.models as models
import app.schemas as schemas
from app.utils import generate_short_code
from fastapi.middleware.cors import CORSMiddleware
from pydantic import HttpUrl
import os

models.Base.metadata.create_all(bind=engine)
app = FastAPI(title="URL Shortener API")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/shorten", response_model=schemas.URLInfo)
def create_short_url(url: schemas.URLCreate, db: Session = Depends(get_db)):
    """
    Create a shortened URL from a long URL.
    
    - **long_url**: The URL to be shortened (must be a valid HTTP/HTTPS URL)
    """
    try:
        # Generate a unique short code
        short_code = generate_short_code()
        while db.query(models.URL).filter_by(short_code=short_code).first():
            short_code = generate_short_code()
        
        # Create the URL record
        db_url = models.URL(long_url=str(url.long_url), short_code=short_code)
        db.add(db_url)
        db.commit()
        db.refresh(db_url)
        
        # Generate the short URL
        base_url = os.getenv("BASE_URL", "http://localhost:8000")
        short_url = f"{base_url}/{short_code}"
        
        return {
            "long_url": db_url.long_url,
            "short_code": db_url.short_code,
            "short_url": short_url
        }
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/{short_code}")
def redirect_url(short_code: str, db: Session = Depends(get_db)):
    """
    Redirect to the original URL using the short code.
    
    - **short_code**: The short code generated for the URL
    """
    db_url = db.query(models.URL).filter_by(short_code=short_code).first()
    if db_url:
        return RedirectResponse(db_url.long_url)
    raise HTTPException(status_code=404, detail="URL not found")
