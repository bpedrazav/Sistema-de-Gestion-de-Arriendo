class ErrorNegocio(Exception):
    pass

class StockInsuficienteError(ErrorNegocio):
    pass

class ArriendoYaDevueltoError(ErrorNegocio):    
    pass

class EntidadNoEncontradaError(ErrorNegocio):    
    pass

class ValidacionError(ErrorNegocio):
    pass

class RegistroVinculadoError(ErrorNegocio):
    pass