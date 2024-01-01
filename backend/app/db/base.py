from flask_sqlalchemy import SQLAlchemy
import sqlalchemy
from sqlalchemy.orm import scoped_session, sessionmaker, declarative_base
db: SQLAlchemy = SQLAlchemy()

nextpool = None
nextsession = None
NextBase = None
def init_nextpool(conn):
    global nextpool, nextsession
    nextpool = sqlalchemy.create_engine(
        "mysql+pymysql://",
        creator=conn
    )
    nextsession = scoped_session(sessionmaker(autocommit=False, autoflush=False, bind=nextpool))
    NextBase = declarative_base()
    NextBase.query = nextsession.query_property()
    
