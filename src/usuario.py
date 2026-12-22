class Usuario:
    def __init__(self, id, nome, email):
        if not nome.strip():
            raise ValueError("O nome não pode ser vazio")
        if "@" not in email:
            raise ValueError("E-mail inválido")
        self.id = id
        self.nome = nome
        self.email = email
