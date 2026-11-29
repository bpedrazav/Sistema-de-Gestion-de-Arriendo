from datetime import date
from sqlalchemy.orm import joinedload
from conexion import obtenerSesion
from modelos import Categoria, Equipos, Clientes, Arriendo
from fabricas import FabricaEquipos
from excepciones import StockInsuficienteError, ArriendoYaDevueltoError, EntidadNoEncontradaError, ValidacionError, RegistroVinculadoError


class ServicioSistema:
    def __init__(self):
        self.fabrica = FabricaEquipos()

    def crear_categoria(self, nombre, descripcion=""):
        if not nombre.strip(): #si esta vacio
            raise ValidacionError("el nombre no puede estar vacio")

        session = obtenerSesion()
        try:
            nueva = Categoria(nombre=nombre.strip(), descripcion=descripcion.strip())
            session.add(nueva)
            session.commit() #si esta weno se añade y commitea
            session.refresh(nueva)
            return nueva
        finally:
            session.close() #se cierra la sesion de la consulta

    def listar_categoria(self):
        session = obtenerSesion()
        try:
            return session.query(Categoria).all() #se va a buscar nomas la categoria
        finally:
            session.close()

    def actualizar_categoria(self, categoria_id, nombre, descripcion=""):
        if not nombre.strip():
            raise ValidacionError("el nombre no puede estar vacio")

        session = obtenerSesion()
        try:
            cat = session.query(Categoria).filter_by(id=categoria_id).first()
            if not cat:
                raise EntidadNoEncontradaError("la categoria no existe")
            cat.nombre = nombre.strip()
            cat.descripcion = descripcion.strip()
            session.commit()
        finally:
            session.close()

    def eliminar_categoria(self, categoria_id):
        session = obtenerSesion()
        try:
            cat = session.query(Categoria).filter_by(id=categoria_id).first()
            if not cat:
                raise EntidadNoEncontradaError("la categoria no existe")
            if session.query(Equipos).filter_by(categoria_id=categoria_id).first():
                raise RegistroVinculadoError("no se puede eliminar: tiene equipos asociados")
            session.delete(cat)
            session.commit()
        finally:
            session.close()

#_______________________________________________________EQUIPOS__________________________

    def crear_equipo(self, tipo, nombre, categoria_id, precio_diario, stock_total):
        if not nombre.strip():
            raise ValidacionError("el equipo tiene que tener nombre")
        if precio_diario <= 0:
            raise ValidacionError("el precio tiene que ser mayor a 0")
        if stock_total < 0:
            raise ValidacionError("el stock no puede ser negativo")
# _________TODO ESTO ES PARA VERIFICAR Q SE CUMPLEN LAS COSAS ASI NO LLORA AJKSDJKA

        session = obtenerSesion()
        try:
            categoria = session.query(Categoria).filter_by(id=categoria_id).first()

            if not categoria:
                raise EntidadNoEncontradaError("la categoria no existe") #si no existe reclama

            nuevo_equipo = self.fabrica.crear_equipo(
                tipo=tipo,
                nombre=nombre.strip(),
                categoria_id=categoria_id,
                precio_diario=precio_diario,
                stock_total=stock_total
            ) #crea el equipo
            session.add(nuevo_equipo) #lo añade en la sesion creada
            session.commit() #le hace commit epico
            session.refresh(nuevo_equipo) # actualiza la db
            return nuevo_equipo# se retorna ya todo listo okei
        finally:
            session.close() #se cierra

    def listar_equipos(self, solo_disponibles=False):
        session = obtenerSesion()
        try:
            consulta = session.query(Equipos).options(joinedload(Equipos.categoria))
            if solo_disponibles:
                consulta = consulta.filter(Equipos.stock_disponible > 0)
            return consulta.all()
        finally:
            session.close()

    def actualizar_equipo(self, equipo_id, nombre, categoria_id, precio_diario, stock_total):
        if not nombre.strip() or precio_diario <= 0 or stock_total < 0:
            raise ValidacionError("datos del equipo invalidos")

        session = obtenerSesion()
        try:
            eq = session.query(Equipos).filter_by(id=equipo_id).first()
            if not eq:
                raise EntidadNoEncontradaError("el equipo no existe")

            arrendadas = eq.stock_total - eq.stock_disponible
            if stock_total < arrendadas:
                raise ValidacionError(f"hay {arrendadas} unidades arrendadas, el stock no puede ser menor")

            eq.nombre = nombre.strip()
            eq.categoria_id = categoria_id
            eq.precio_diario = precio_diario
            eq.stock_total = stock_total
            eq.stock_disponible = stock_total - arrendadas
            session.commit()
        finally:
            session.close()

    def eliminar_equipo(self, equipo_id):
        session = obtenerSesion()
        try:
            eq = session.query(Equipos).filter_by(id=equipo_id).first()
            if not eq:
                raise EntidadNoEncontradaError("el equipo no existe")
            if session.query(Arriendo).filter_by(equipo_id=equipo_id).first():
                raise RegistroVinculadoError("no se puede eliminar: tiene arriendos registrados")
            session.delete(eq)
            session.commit()
        finally:
            session.close()

#___________________________________clientes____________________________________________________

    def crear_cliente(self, nombre, correo, telefono=""):
        if not nombre.strip() or not correo.strip(): #si estan vacios llora
            raise ValidacionError("el nombre y el correo son obligatorios")

        session = obtenerSesion()
        try:
            existente = session.query(Clientes).filter_by(correo=correo.strip()).first() #va a buscarlo con filtros
            if existente:
                raise ValidacionError("ya existe un cliente conn este correo") #llora como beiiiiiiiiibi

            nuevo = Clientes(nombre=nombre.strip(), correo=correo.strip(), telefono=telefono.strip()) #le asigna las caracteristicas
            session.add(nuevo)
            session.commit()
            session.refresh(nuevo)
            return nuevo
        finally:
            session.close() # se cierra la sesion

    def listar_clientes(self): #busca los clientes xddd
        session = obtenerSesion()
        try:
            return session.query(Clientes).all()
        finally:
            session.close()

    def actualizar_cliente(self, cliente_id, nombre, correo, telefono=""):
        if not nombre.strip() or not correo.strip():
            raise ValidacionError("el nombre y el correo son obligatorios")

        session = obtenerSesion()
        try:
            cli = session.query(Clientes).filter_by(id=cliente_id).first()
            if not cli:
                raise EntidadNoEncontradaError("el cliente no existe")
            cli.nombre = nombre.strip()
            cli.correo = correo.strip()
            cli.telefono = telefono.strip()
            session.commit()
        finally:
            session.close()

    def eliminar_cliente(self, cliente_id):
        session = obtenerSesion()
        try:
            cli = session.query(Clientes).filter_by(id=cliente_id).first()
            if not cli:
                raise EntidadNoEncontradaError("el cliente no existe")
            if session.query(Arriendo).filter_by(cliente_id=cliente_id).first():
                raise RegistroVinculadoError("no se puede eliminar: tiene arriendos registrados")
            session.delete(cli)
            session.commit()
        finally:
            session.close()

# _________________________arriendos y devoluciones______________________________________________________________________________________________

    def registrar_arriendo(self, cliente_id, equipo_id, cantidad, fecha_fin_prevista):
        if cantidad <= 0: #revisa q sea positivo
            raise ValidacionError("para arrendar la cantidad debe ser mayor que 0")
        if fecha_fin_prevista < date.today():
            raise ValidacionError("la fecha de entrega no puede ser del pasado")

        session = obtenerSesion()
        try:
            cliente = session.query(Clientes).filter_by(id=cliente_id).first() #va a buscar y lo guarda en variablwe
            if not cliente:
                raise EntidadNoEncontradaError("el cliente no existe") #si la variable le dice que no manda error

            equipo = session.query(Equipos).filter_by(id=equipo_id).first() #lo mismo con equipo
            if not equipo:
                raise EntidadNoEncontradaError("el equipo no existe")

            if equipo.stock_disponible < cantidad:
                raise StockInsuficienteError(f"Stock insuficiente, quedan {equipo.stock_disponible} disponibles")

            equipo.stock_disponible -= cantidad

            nuevo_arriendo = Arriendo(
                cliente_id=cliente_id,
                equipo_id=equipo_id,
                fecha_inicio=date.today(),
                fecha_fin_prevista=fecha_fin_prevista,
                cantidad=cantidad,
                estado="ACTIVO"
            ) #le pone estado activo para que quede bien

            session.add(nuevo_arriendo)
            session.commit()
            session.refresh(nuevo_arriendo)
            return nuevo_arriendo
        except Exception:
            session.rollback() #se apreta Ctrl + z si paso algo
            raise
        finally:
            session.close()

    def devolver_arriendo(self, arriendo_id):
        session = obtenerSesion()
        try:
            arriendo = session.query(Arriendo).filter_by(id=arriendo_id).first()
            if not arriendo:
                raise EntidadNoEncontradaError("el arriendo no existe")

            if arriendo.estado == "DEVUELTO":
                raise ArriendoYaDevueltoError("este arriendo ya fue devuelto")

            equipo = session.query(Equipos).filter_by(id=arriendo.equipo_id).first()
            if equipo:
                equipo.stock_disponible += arriendo.cantidad #si se devuelve se suma lo q faltaba en el stock

            arriendo.estado = "DEVUELTO"
            session.commit()
            session.refresh(arriendo)
            return arriendo
        except Exception:
            session.rollback()
            raise
        finally:
            session.close()

    def listar_arriendos(self, solo_activos=False):
        session = obtenerSesion()
        try:
            consulta = session.query(Arriendo).options(joinedload(Arriendo.equipo),joinedload(Arriendo.cliente))
            if solo_activos:
                consulta = consulta.filter_by(estado="ACTIVO") #filtra por activos
            return consulta.all() #devuelve los activos
        finally:
            session.close()

    def actualizar_equipo(self, equipo_id, nombre, categoria_id, precio_diario, stock_total):
        if not nombre.strip():
            raise ValidacionError("El nombre del equipo es obligatorio")
        if precio_diario <= 0:
            raise ValidacionError("El precio debe ser mayor a 0")
        if stock_total < 0:
            raise ValidacionError("El stock no puede ser negativo")

        session = obtenerSesion()
        try:
            eq = session.query(Equipos).filter_by(id=equipo_id).first()
            if not eq:
                raise EntidadNoEncontradaError("El equipo no existe")

            arrendadas = eq.stock_total - eq.stock_disponible
            if stock_total < arrendadas:
                raise ValidacionError(f"Hay {arrendadas} unidades arrendadas, el stock total no puede ser menor")

            eq.nombre = nombre.strip()
            eq.categoria_id = categoria_id
            eq.precio_diario = precio_diario
            eq.stock_total = stock_total
            eq.stock_disponible = stock_total - arrendadas
            session.commit()
            return eq
        except Exception:
            session.rollback()
            raise
        finally:
            session.close()

    def eliminar_equipo(self, equipo_id):
        session = obtenerSesion()
        try:
            eq = session.query(Equipos).filter_by(id=equipo_id).first()
            if not eq:
                raise EntidadNoEncontradaError("El equipo no existe")

            if session.query(Arriendo).filter_by(equipo_id=equipo_id).first():
                raise RegistroVinculadoError("No se puede eliminar: tiene arriendos registrados")

            session.delete(eq)
            session.commit()
        except Exception:
            session.rollback()
            raise
        finally:
            session.close()

    def actualizar_cliente(self, cliente_id, nombre, correo, telefono=""):
        if not nombre.strip() or not correo.strip():
            raise ValidacionError("Nombre y correo son obligatorios")

        session = obtenerSesion()
        try:
            cli = session.query(Clientes).filter_by(id=cliente_id).first()
            if not cli:
                raise EntidadNoEncontradaError("El cliente no existe")

            cli.nombre = nombre.strip()
            cli.correo = correo.strip()
            cli.telefono = telefono.strip()
            session.commit()
            return cli
        except Exception:
            session.rollback()
            raise
        finally:
            session.close()

    def eliminar_cliente(self, cliente_id):
        session = obtenerSesion()
        try:
            cli = session.query(Clientes).filter_by(id=cliente_id).first()
            if not cli:
                raise EntidadNoEncontradaError("El cliente no existe")

            if session.query(Arriendo).filter_by(cliente_id=cliente_id).first():
                raise RegistroVinculadoError("No se puede eliminar: tiene arriendos registrados")

            session.delete(cli)
            session.commit()
        except Exception:
            session.rollback()
            raise
        finally:
            session.close()