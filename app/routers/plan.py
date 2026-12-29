from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.plan import Plan
from app.schemas.plan import PlanCreate

router = APIRouter(
    prefix="/plans",
    tags=["Plans"],
)

@router.get("")
async def get_plans(
    db: Session = Depends(get_db),
):
    plans = db.query(Plan).all()
    return plans


@router.post("")
async def create_plan(plan: PlanCreate, db: Session = Depends(get_db)):
    new_plan = PlanCreate(
        title=plan.title, 
        date_from=plan.date_from, 
        date_to=plan.date_to
        )
        
    db.add(new_plan)
    db.commit()
    db.refresh(new_plan)

    return new_plan