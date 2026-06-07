from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = "mysql+pymysql://pRdochUDpvqMRC8.root:WKdgKmrnIFp84ymi@gateway01.ap-southeast-1.prod.aws.tidbcloud.com:4000/test"

engine = create_engine(
    DATABASE_URL,
    connect_args={
        "ssl": {
            "ssl": {}
        }
    }
)

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()