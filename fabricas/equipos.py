from modelos import Equipos
from nucleo.excepciones import ValidacionError


class CreadorEquipo:
    def fabricar(self, nombre, categoria_id, precio_diario, stock_total):
        raise NotImplementedError("cada clase heredada tiene que implementar su propio metodo")


class CreadorAcuatico(CreadorEquipo):
    def fabricar(self, nombre, categoria_id, precio_diario, stock_total):
        if stock_total <= 0: #sii es menor q cero
            raise ValidacionError("los equipos deben tener almenos 1 unidad al inicio")
        return Equipos(
            nombre = nombre,
            categoria_id = categoria_id,
            precio_diario = precio_diario,
            stock_total = stock_total,
            stock_disponible = stock_total) #crea las caracteristicas del equipo acuatico

class CreadorMontaña(CreadorEquipo):
    def fabricar(self, nombre, categoria_id, precio_diario, stock_total):
        return Equipos(
            nombre=nombre,
            categoria_id=categoria_id,
            precio_diario=precio_diario,
            stock_total=stock_total,
            stock_disponible=stock_total) #lo mismo


class CreadorCancha(CreadorEquipo):
    def fabricar(self, nombre, categoria_id, precio_diario, stock_total):
        return Equipos(
            nombre=nombre,
            categoria_id=categoria_id,
            precio_diario=precio_diario,
            stock_total=stock_total,
            stock_disponible=stock_total) #lo #mismo #aca #tambien

    
class FabricaEquipos:
    def crear_equipo(self, tipo, nombre, categoria_id, precio_diario, stock_total):
        tipo=tipo.lower()

        if tipo=="acuatico":
            creador = CreadorAcuatico()
        elif tipo =="montaña":
            creador =CreadorMontaña()
        else:
            creador= CreadorCancha()
        return creador.fabricar(nombre, categoria_id, precio_diario, stock_total) #crea el equipo
