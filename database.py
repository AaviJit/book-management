from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base


# DATABASE_URL = "mysql+pymysql://root:root@localhost:3306/training"
DATABASE_URL = "postgresql+psycopg2://training_h7of_user:1tkgs5XIdDUWlxRqcUICqsZw5fGXQ7Lr@dpg-dc58nj7f3r2c73dv2u1g-a.oregon-postgres.render.com/training_h7of"
engine = create_engine(DATABASE_URL)
session_local = sessionmaker(autocommit=False, autoflush=False, bind=engine)
base = declarative_base()