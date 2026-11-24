class ErrorNegocio(Exception): #se crean las excepciones para q esten personalizadas despues
    pass

class StockInsuficienteError(ErrorNegocio): #y no crashee el programa epico
    pass

class ArriendoYaDevueltoError(ErrorNegocio):    
    pass

class EntidadNoEncontradaError(ErrorNegocio):    
    pass

class ValidacionError(ErrorNegocio):
    pass

class RegistroVinculadoError(ErrorNegocio):
    pass