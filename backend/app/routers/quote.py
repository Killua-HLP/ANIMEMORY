from fastapi import APIRouter, Depends, HTTPException, status
from app.models.quote import Quote
from app.schemas.quote import QuoteCreate, QuoteResponse
from app.models.user import User
from app.dependencies.auth import get_current_user
from app.database import get_db
from sqlalchemy.orm import Session

router = APIRouter(prefix="/quotes",tags=["Quotes"])

@router.post("/", response_model=QuoteResponse, status_code=201)
def quotes_create(quote_data: QuoteCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)):

    new_quote = Quote(
        content = quote_data.content,
        user_id = current_user.id,
        anime_id = quote_data.anime_id,
        character_name = quote_data.character_name,
        episode_number = quote_data.episode_number
    )
    db.add(new_quote)
    db.commit()

    db.refresh(new_quote)
    return new_quote

@router.get("/{quote_id}", response_model=QuoteResponse)
def get_quote(quote_id: int, db: Session = Depends(get_db)):
    quote = db.query(Quote).filter(
        Quote.id == quote_id
    ).first()

    if quote is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Quote not found"
        )
    return quote

