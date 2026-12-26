from fastapi import APIRouter, Depends, Query, HTTPException
from sqlmodel import Session, select, func, col
from models import Review, ReviewCreate, ReviewRead, ReviewUpdate
from database import get_session

router = APIRouter(prefix="/api/v1/reviews", tags=["reviews"])


# Create Review
@router.post("/", response_model=ReviewRead)
def create_review(review: ReviewCreate, session: Session = Depends(get_session)):
    db_review = Review(**review.model_dump())
    session.add(db_review)
    session.commit()
    session.refresh(db_review)

    return db_review


# Get Reviews
@router.get("/", response_model=list[ReviewRead])
def list_review(
    playname: str | None = Query(None, description="Filter By Play Name"),
    skip: int = Query(0, ge=0, description="Number of review to skip"),
    limit: int = Query(10, ge=1, le=50, description="Max review to return"),
    session: Session = Depends(get_session),
):
    query = select(Review)

    if playname:
        query = query.where(Review.play_name == playname)

    query = query.offset(skip).limit(limit)

    # execture the query
    return session.exec(query).all()


@router.get("/avarage/{play_name}")
def get_average_rating(playname: str, session: Session = Depends(get_session)):
    result = session.exec(
        select(func.avg(Review.rating), func.count(col(Review.id))).where(
            Review.play_name == playname
        )
    ).one()

    avg_rating, total_reviews = result

    # Handle the case where no reviews exist for this play
    if total_reviews == 0 or avg_rating is None:
        return {"play_name": playname, "average_rating": 0.0, "total_reviews": 0}

    return {
        "play_name": playname,
        "average_rating": round(float(avg_rating), 2),
        "total_reviews": total_reviews,
    }


@router.get("/{review_id}", response_model=ReviewRead)
def get_review(review_id: int, session: Session = Depends(get_session)):
    review = session.get(Review, review_id)

    if not review:
        raise HTTPException(status_code=404, detail="No Review")

    return review


@router.patch("/{review_id}", response_model=ReviewRead)
def update_review(
    review_id: int, updateReview: ReviewUpdate, session: Session = Depends(get_session)
):
    review = session.get(Review, review_id)

    if not review:
        raise HTTPException(status_code=404, detail="No Review")

    update_date = updateReview.model_dump(exclude_unset=True)

    for key, value in update_date.items():
        setattr(review, key, value)

    session.add(review)
    session.commit()

    session.refresh(review)

    return review


@router.delete("/{review_id}")
def delete_review(review_id: int, session: Session = Depends(get_session)):
    review = session.get(Review, review_id)

    if not review:
        raise HTTPException(status_code=404, detail="No Review")

    session.delete(review)
    session.commit()

    return {"message": "Review Delete"}
