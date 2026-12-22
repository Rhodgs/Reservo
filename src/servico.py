from itertools import count
from sala import Sala
from usuario import Usuario
from reserva import Reserva

class Reservo:
    def __init__(self):
        self.salas = {}
        self._ids_sala = count(1)   # gera 1, 2, 3...

    def cadastrar_sala(self, nome, capacidade):
        sala = Sala(next(self._ids_sala), nome, capacidade)
        self.salas[sala.id] = sala
        return sala.id              # regra RF01
