from datetime import timedelta
from enum import Enum

class Reserva:
    def __init__(self, id, sala, usuario, inicio, fim):
        if fim <= inicio:
            raise ValueError("O fim da reserva deve ser depois do início")
        if fim - inicio > timedelta(hours=4):
            raise ValueError("A reserva dura no máximo 4 horas")
        self.id = id
        self.sala = sala
        self.usuario = usuario
        self.inicio = inicio
        self.fim = fim
        self.status = Status.ATIVA

    def conflita_com(self, outra):
        if self.sala != outra.sala:
            return False
        if Status.CANCELADA in (self.status, outra.status):
            return False
        return self.inicio < outra.fim and outra.inicio < self.fim

    def cancelar(self, agora):
        if self.status != Status.ATIVA:
            raise ValueError("A reserva já está cancelada")
        if agora >= self.inicio:
            raise ValueError("A reserva já começou")
        self.status = Status.CANCELADA
