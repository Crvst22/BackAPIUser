from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

### mysql+pymysql://<usuario>:<contraseña>@<host>:<puerto>/<nombre_base_datos>

DATABASE_URL = "mysql+pymysql://root:Crvst7027.@localhost:3306/billing_db"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
