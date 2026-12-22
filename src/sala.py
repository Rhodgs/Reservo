class Sala:
    def __init__(self, id, nome, capacidade):
        if not nome.strip():
            raise ValueError("O nome não pode ser vazio")
        if capacidade <= 0:
            raise ValueError("A capacidade deve ser maior que zero")
        self.id = id
        self.nome = nome
        self.capacidade = capacidade
