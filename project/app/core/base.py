from sqlalchemy.orm import DeclarativeBase

# 모든 데이터베이스 모델의 부모가 될 기본 클래스
class Base(DeclarativeBase):
    pass