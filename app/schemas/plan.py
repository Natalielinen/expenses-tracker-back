from pydantic import BaseModel, Field, model_validator
from datetime import date

# Запланированные (обязательные) расходы
class PlanExpenseCreate(BaseModel):
    percent: int | None = Field(default=None, ge=1, le=100) # необязательное поле
    fixed_amount: int | None = Field(default=None, ge=1) # необязательное поле в копейках/центах
    title: str = Field(min_length=1, max_length=100)

    @model_validator(mode="after") # валидация, должно быть либо percent, либо fixedAmount
    def validate_amount(self):
        if (self.percent is None) == (self.fixed_amount is None):
            raise ValueError(
                "Укажите либо percent, либо fixed_amount"
            )

        return self

class PlanExpenseResponse(BaseModel):
    id: int
    percent: int | None
    fixed_amount: int | None
    title: str
    sum: int # не хранить в БД, но вычислять на беке


class PlanExpensesResponse(BaseModel):
    items: list[PlanExpenseResponse]
    total_sum: int
    total_count: int

class ExpenseCreate(BaseModel):
    sum: int = Field(ge=0)
    title: str = Field(min_length=1, max_length=100)
    date: date  

class ExpenseResponse(BaseModel):
    id: int
    sum: int
    title: str
    date: date  

class ExpensesResponse(BaseModel):
    items: list[ExpenseResponse]
    total_sum: int
    total_count: int        

class IncomeCreate(BaseModel):
    sum: int = Field(ge=0)
    title: str = Field(min_length=1, max_length=100)
    date: date

class IncomeResponse(BaseModel):
    id: int
    sum: int 
    title: str
    date: date  

class IncomesResponse(BaseModel):
    items: list[IncomeResponse]
    total_sum: int
    total_count: int      

class PlanCreate(BaseModel):
    title: str = Field(min_length=5, max_length=50)
    date_from: date
    date_to: date  

    @model_validator(mode="after") # проверяет, что dateFrom не позже dateTo
    def validate_dates(self):
        if self.date_from > self.date_to:
            raise ValueError("date_from не может быть позже date_to")

        return self  

class PlanResponse(BaseModel):
    id: int
    title: str
    date_from: date
    date_to: date

    plan_expenses: PlanExpensesResponse
    expenses: ExpensesResponse
    incomes: IncomesResponse

    balance: int # вычисляемое поле: incomes - (plan_expenses + expenses)


