from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
 

DATABASE_URL = "sqlite:///sistema_arriendo.db" #crea la ruta d el archivo

engine = create_engine(DATABASE_URL, echo=False) #echo=false es para k no imprima todas las sentencias sql

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine) #hace sesiones distintas para consultar o guardar datos
Base = declarative_base() #es la clase padre del ORM

def iniciarDB():
    import modelos #para q no se haga un bucle
    Base.metadata.create_all(bind=engine)
    print("ya esta joya andando")
    
def obtenerSesion():
    session = SessionLocal()
    try:
        return session
    except Exception: 
        session.close() #si algo falla se cierra nomas
        raise