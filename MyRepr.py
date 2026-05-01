"""
Metaclass responsável por injetar automaticamente um __repr__ customizado
em todas as classes que a utilizam.

Isso facilita debugging e inspeção de objetos sem precisar reescrever __repr__
em cada classe manualmente.
"""


def my_repr(self):
    """Retorna representação padrão baseada nos atributos da instância."""
    class_name = type(self).__name__
    return f"{class_name}: {self.__dict__}"


class Meta(type):
    """
    Metaclass que sobrescreve o método __repr__ das classes criadas.

    Toda classe que utilizar essa metaclass terá um __repr__ padronizado.
    """

    def __new__(cls, name, bases, namespace, /, **kwds):
        instancia = super().__new__(cls, name, bases, namespace, **kwds)
        instancia.__repr__ = my_repr
        return instancia
