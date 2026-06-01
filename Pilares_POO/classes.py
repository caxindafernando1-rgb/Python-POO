from abc import ABC, abstractmethod
class Pessoa(ABC):
      def __init__(self, nome = "", idade = 0):
            self.nome = nome
            self.idade = idade

      def fazer_aniversario(self):
            self.idade += 1
      
      @abstractmethod
      def estudadar(self):
            pass


class Aluno(Pessoa):
      def __init__(self, nome, idade, curso, turma):
            super().__init__(nome, idade)
            self.curso = curso
            self.turma = turma

      def fazer_matricula(self):
            print(f"O aluno {self.nome} fez a matricula")

      def estudadar(self):
            print(f"{self.nome} esta estudando para as provas")

class Professor(Pessoa):
      def __init__(self, nome, idade, especialidade, nivel):
            super().__init__(nome, idade)
            self.especialidade = especialidade
            self.nivel = nivel
      
      def dar_aula(self):
            print(f"o professor {self.nome} deu aulas")

      def estudadar(self):
            print(f"{self.nome} esta estudando para se especializar em {self.especialidade}")


class Funcionario(Pessoa):
      def __init__(self, nome, idade, cargo, setor):
            super().__init__(nome, idade)
            self.cargo = cargo
            self.setor = setor

      def bater_ponto(self):
            print(f" A funcionaria {self.nome} bateu pontos ")

      def estudadar(self):
            print(f"{self.nome} esta estudando para uma promução")
