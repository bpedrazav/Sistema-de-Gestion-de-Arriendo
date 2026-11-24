import enum
from datetime import date, datetime
from sqlalchemy import Column, Integer, String, Float, Date, DateTime, ForeignKey, Enum as SqlEnum, CheckConstraint
from sqlalchemy.orm import relationship, Mapped, mapped_column
from base_datos.conexion import Base


class Categoria(Base):
    __tablename__ = "categorias"


    id: Mapped[int] = mapped_column(Integer, autoincrement = True, primary_key = True)
    nombre: Mapped[str] = mapped_column(String(100), unique = True, nullable = False)
    descripcion: Mapped[str] = mapped_column(String(100), nullable = True)

    equipos: Mapped[list["Equipos"]] = relationship("Equipos", back_populates="categoria") #propiedad virtual de sqlalchemy, como las fk algo asi

class Equipos(Base):
    __tablename__ = "equipos"
    __table_args__ = (
    CheckConstraint("precio_diario > 0", name="check_precio_positivo"), #las restricciones sino llora
    CheckConstraint("stock_total >= 0", name="check_stock_total_positivo"),
    CheckConstraint("stock_disponible >= 0", name="check_stock_disp_positivo"),
    CheckConstraint("stock_disponible <= stock_total", name="check_stock_disp_menor_total"),
)

    id: Mapped[int] = mapped_column(Integer, primary_key= True)
    nombre: Mapped[str] = mapped_column(String(150), nullable= False, unique=True)
    categoria_id: Mapped[int] = mapped_column(ForeignKey("categorias.id"), nullable=False)
    precio_diario: Mapped[float] = mapped_column(Float, nullable=False)
    stock_total:  Mapped[int] = mapped_column(Integer, nullable= False)
    stock_disponible: Mapped[int] = mapped_column(Integer, nullable= False)

    categoria: Mapped["Categoria"] = relationship("Categoria", back_populates="equipos")
    arriendos: Mapped[list["Arriendo"]] = relationship("Arriendo", back_populates="equipo") #propiedad virtual de sqlalchemy, como las fk algo asi

class Clientes(Base):
    __tablename__ = "clientes"

    id: Mapped[int] = mapped_column(Integer, primary_key = True)
    nombre: Mapped[str] = mapped_column(String(150), nullable= False)
    correo: Mapped[str] = mapped_column(String(120), nullable= False, unique=True)
    telefono: Mapped[str] = mapped_column(String(150), nullable= True)

    arriendos: Mapped[list["Arriendo"]] = relationship("Arriendo", back_populates="cliente") #propiedad virtual de sqlalchemy, como las fk algo asi

class Arriendo(Base):
    __tablename__ = "arriendo"

    id: Mapped[int] = mapped_column(Integer, primary_key = True)
    equipo_id: Mapped[int] = mapped_column(ForeignKey("equipos.id"), nullable=False)
    cliente_id: Mapped[int] = mapped_column(ForeignKey("clientes.id"), nullable=False)
    fecha_inicio: Mapped[date] = mapped_column(Date, nullable= False, default=date.today)
    fecha_fin_prevista: Mapped[date] = mapped_column(Date, nullable= False, default=date.today) #esta default como hoy
    cantidad: Mapped[int] = mapped_column(Integer, nullable= False)
    estado: Mapped[str] = mapped_column(String(20), nullable= False, default="ACTIVO")

    equipo: Mapped["Equipos"] = relationship("Equipos", back_populates="arriendos")
    cliente: Mapped["Clientes"] = relationship("Clientes", back_populates="arriendos")