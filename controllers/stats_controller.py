from sqlalchemy import func, select
from sqlalchemy.orm import Session

from models.user import User
from schemas.stats import AverageAgeResponse, CityCount, CountResponse, TopCitiesResponse


def get_user_count(db: Session) -> CountResponse:
    total = db.scalar(select(func.count()).select_from(User)) or 0
    return CountResponse(total_users=total)


def get_average_age(db: Session) -> AverageAgeResponse:
    average = db.scalar(select(func.avg(User.age)))
    safe_average = float(average) if average is not None else 0.0
    return AverageAgeResponse(average_age=round(safe_average, 2))


def get_top_cities(db: Session) -> TopCitiesResponse:
    rows = db.execute(
        select(User.city, func.count(User.id).label("count"))
        .group_by(User.city)
        .order_by(func.count(User.id).desc(), User.city.asc())
        .limit(3)
    ).all()

    cities = [CityCount(city=row[0], count=row[1]) for row in rows]
    return TopCitiesResponse(cities=cities)
