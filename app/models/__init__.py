from app import db

# Professor -> Turma -> Aluno

class Professor(db.Model):
    __tablename__ = 'professores'

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)

    #relação: um professor pode ter várias turmas
    turmas = db.relationship("Turma", back_populates="professor", cascade="all, delete")

    def __repr__(self):
        return f"<Professor {self.nome}>"

class Turma(db.Model):
    __tablename__ = 'turmas'

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)

    #chave estrangeira para Professor
    professor_id = db.Column(db.Integer, db.ForeignKey('professores.id'), nullable=False)

    #relação: uma turma pertence a um professor
    professor = db.relationship("Professor", back_populates="turmas")

    #relação: uma turma pode ter vários alunos
    alunos = db.relationship("Aluno", back_populates="turma", cascade="all, delete")

    def __repr__(self):
        return f"<Turma {self.nome}>"

class Aluno(db.Model):
    __tablename__ = 'alunos'

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)

    #chave estrangeira para Turma
    turma_id = db.Column(db.Integer, db.ForeignKey('turmas.id'), nullable=False)

    #relação: um aluno pertence a uma turma
    turma = db.relationship("Turma", back_populates="alunos")

    def __repr__(self):
        return f"<Aluno {self.nome}>"