from rich import inspect, print
from classes import Professor, Aluno, Funcionario

def main():

      a1 = Aluno("Fernando", 19, "ELETRÔNICA", "ET12AT") 
      a1.fazer_aniversario() 
      a1.fazer_matricula()
      inspect(a1, methods=True)

      p1 = Professor("José", 57, "Telecomunicações", "Mestre")
      p1.dar_aula()
      inspect(p1, methods=True)


if __name__ == "__main__":
      main()       