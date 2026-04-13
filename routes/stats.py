from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from controllers.stats_controller import get_average_age, get_top_cities, get_user_count
from db import get_db
from schemas.stats import AverageAgeResponse, CountResponse, TopCitiesResponse

router = APIRouter(prefix="/stats", tags=["Statistics"])


@router.get("/count", response_model=CountResponse, status_code=status.HTTP_200_OK)
def stats_count(db: Session = Depends(get_db)) -> CountResponse:
    return get_user_count(db=db)


@router.get("/average-age", response_model=AverageAgeResponse, status_code=status.HTTP_200_OK)
def stats_average_age(db: Session = Depends(get_db)) -> AverageAgeResponse:
    return get_average_age(db=db)


@router.get("/top-cities", response_model=TopCitiesResponse, status_code=status.HTTP_200_OK)
def stats_top_cities(db: Session = Depends(get_db)) -> TopCitiesResponse:
    return get_top_cities(db=db)
