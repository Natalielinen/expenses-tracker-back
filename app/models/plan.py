from sqlalchemy import String, Integer, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.base import Base

from datetime import date


class Plan(Base):
    __tablename__ = "plans"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    title: Mapped[str] = mapped_column(
        String(200),
    )

    balance: Mapped[int] = mapped_column(
        Integer,
        default=0
    )

    date_from: Mapped[date] = mapped_column()

    date_to: Mapped[date] = mapped_column()

    expenses: Mapped[list["Expense"]] = relationship(
        back_populates="plan"
    )

    incomes: Mapped[list["Income"]] = relationship(
        back_populates="plan"
    )

    plan_expenses: Mapped[list["PlanExpense"]] = relationship(
        back_populates="plan"
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
    )


class Expense(Base):
    __tablename__ = "expenses"

    id: Mapped[int] = mapped_column(primary_key=True)

    sum: Mapped[int] = mapped_column(
        Integer
    )

    title: Mapped[str] = mapped_column(
        String(100)
    )

    expense_date: Mapped[date] = mapped_column()

    plan_id: Mapped[int] = mapped_column(
        ForeignKey("plans.id")
    )

    plan: Mapped["Plan"] = relationship(
        back_populates="expenses"
    )

class Income(Base):
    __tablename__ = "incomes"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    sum: Mapped[int] = mapped_column(
        Integer
    )

    title: Mapped[str] = mapped_column(
        String(100)
    )

    income_date: Mapped[date] = mapped_column()

    plan_id: Mapped[int] = mapped_column(
        ForeignKey("plans.id")
    )

    plan: Mapped["Plan"] = relationship(
        back_populates="incomes"
    )    


class PlanExpense(Base):
    __tablename__ = "plan_expenses"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    title: Mapped[str] = mapped_column(
        String(100)
    )

    percent: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True
    )

    fixed_amount: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True
    )

    plan_id: Mapped[int] = mapped_column(
        ForeignKey("plans.id")
    )

    plan: Mapped["Plan"] = relationship(
        back_populates="plan_expenses"
    )