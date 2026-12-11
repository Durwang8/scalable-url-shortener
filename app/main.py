from fastapi import FastAPI, Depends, HTTPException
from fastapi.responses import RedirectResponse
from pydantic import BaseModel, HttpUrl , field_validator
from sqlalchemy.orm import Session
from app.database.session import get_db
from app.models.url import URL
from app.services.Base62 import encode_base62
from datetime import datetime,timezone
from typing import Optional
from app.database.redis import redis_client 
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi import Request



app= FastAPI(
    title="url shortner",
    description="a scalablr url shortner",
    version="1.0.0.0"

)
app.mount("/static", StaticFiles(directory="app/static"), name="static")

templates = Jinja2Templates(directory="app/templates")
class URLRequest(BaseModel):
    url:HttpUrl
    expire_at:Optional[datetime]=None

    @field_validator("expire_at")
    @classmethod
    def validate_expire_at(cls, value):
        if value is not None and value.tzinfo is None:
            raise ValueError("Expiration time must include a timezone")

        return value



@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={}
    )

@app.get("/about")
def about():
    return {
        "project":"Scalable URL Shortner",
        "version":"1.0",
        "developer":"Durwang Chavan"
    }



@app.post("/url")
def create_url(data:URLRequest,db:Session=Depends(get_db)):
    try:
        new_url=URL(
            original_url=str(data.url),
            short_code="temporary",
            expire_at=data.expire_at
        )

        db.add(new_url)
        db.flush()

        short_code=encode_base62(new_url.id)

        new_url.short_code=short_code

        db.commit()
        db.refresh(new_url)

        return{
            "original_url": new_url.original_url,
            "short_code": short_code,
            "expire_at" : new_url.expire_at
        }
    except Exception:
        db.rollback()
        raise

@app.get("/{short_code}")
def redirect_url(short_code:str,db:Session=Depends(get_db)):
    cached_url=redis_client.get(f"url:{short_code}")
    print("Redis lookup:", cached_url)
    if cached_url:
        return RedirectResponse(
            url=cached_url,
            status_code=307
        )
    url=db.query(URL).filter(
        URL.short_code==short_code

    ).first()
    
    
    if url is None:
        raise HTTPException(
            status_code=404,
            detail="Short URl not Found"

        )
    if url.expire_at is not None and url.expire_at <= datetime.now(timezone.utc):
            raise HTTPException(
                status_code=410,
                detail="This short URL has expired")
    
    if url.expire_at is not None:
        remaining_second=int(
            (url.expire_at-datetime.now(timezone.utc)).total_seconds()
        )
        
        redis_client.set(
            f"url:{short_code}",
            url.original_url,
            ex=remaining_second
        )
        print("Redis stored:", redis_client.get(f"url:{short_code}"))
    else:
        redis_client.set(
            f"url:{short_code}",
            url.original_url,
            ex=3600
        )
        print("Redis stored:", redis_client.get(f"url:{short_code}"))
    return RedirectResponse(
        url=url.original_url,
        status_code=307
    )

if __name__ =="__main__":
    import uvicorn

    uvicorn.run(
        "app.main:app",
        host="127.0.0.1",
        port=8000,
        reload=True
    )

