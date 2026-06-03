from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from variable import SQLALCHEMY_DATABASE_URL

# 1. Engine: 데이터베이스와 연결하는 "통신망"
engine = create_async_engine(
    SQLALCHEMY_DATABASE_URL, 
    pool_recycle=3600, 
    pool_pre_ping=True
)

# 2. Session Factory: 쿼리 작업을 수행하는 "작업장 공장"
AsyncSessionLocal = async_sessionmaker(
    bind=engine, 
    expire_on_commit=False
)

# 3. Dependency: 작업장을 빌려주고 반납받는 "창구"
async def get_db():
    async with AsyncSessionLocal() as session:
        yield session