# 3. As informações deverão ser persistidas em arquivos do tipo .json
# 4. O programa deverá fazer uso do paradigma de programação orientada a objetos. Portanto as classes do
# programa deverão ser organizadas em seus respectivos módulos.
# 6. Deverão ser criados métodos estáticos ou métodos da classe para funções de uso geral ou mesmo de uso
# comum entre classes.

# Pagina de cadastro!

 # Eu cheguei a conclusão de que ia fazer o projeto de agendamentos nas unidades básicas e saúde. Peguei um exemplo usado em sala de aula e de acordo com outras aulas passadas na sala de aula eu fui construindo o codigo.

# Impot json usei pq para eu poder usar as outras json com esse codigo eu precisaria importar para json.
# import json
# import os
# # # Comecei usando uma cklasse paciente!
# class Paciente:
#     __arquivo = "pacientes.json"

#     def __init__(self, nome, idade, cpf, sintomas):
#         self.__nome = nome
#         self.__idade = idade
#         self.__cpf = cpf
#         self.__sintomas = sintomas

#     @classmethod
#     def cadastrar(cls):
#         print("=== Cadastro de Paciente ===")
#         nome = input("Nome: ")
#         idade = int(input("Idade: "))
#         cpf = input("CPF: ")
#         sintomas = input("Sintomas: ")

# def entrar(cls):
#         print("=== começar ===")
#         nome = input("Nome: ")
#         cpf = input("CPF: ")

# def marcar_consulta(cls):
#         print("=== Marcar consulta ===")
#         nome = input("Nome: ")
#         idade = int(input("Idade: "))
#         cpf = input("CPF: ")
#         sintomas = input("Sintomas: ")
        
        
#         paciente = {
#             "nome": nome,
#             "idade": idade,
#             "cpf": cpf,
#             "sintomas": sintomas
#         }

    
#         if not os.path.exists(cls.__arquivo):
#             with open(cls.__arquivo, "w", encoding="UTF-8") as f:
#                 json.dump([], f) # Se o arquivo não existe, vamos criar uma lista vazia dentro do json.dump 

#         with open(cls.__arquivo, "r", encoding="UTF-8") as f:
#             dados = json.load(f)
# # Aqui ele vai ler os dados já existentes
        
#         dados.append(paciente)
# # Aqui eu adiocei um novo paciente 
    
#         with open(cls.__arquivo, "w", encoding="UTF-8") as f:
#             json.dump(dados, f, ensure_ascii=False, indent=4)

#         print("Paciente cadastrado com sucesso!")

# if __name__ == "__main__":
#     Paciente.cadastrar()
############################################################



import json
import os

class Paciente:
    __arquivo = "pacientes.json"

    def __init__(self, nome, idade, cpf, sintomas):
        self.__nome = nome
        self.__idade = idade
        self.__cpf = cpf
        self.__sintomas = sintomas

    @classmethod
    def cadastrar(cls):
        print("=== Cadastro de Paciente ===")
        nome = input("Nome: ")
        idade = int(input("Idade: "))
        cpf = input("CPF: ")
        sintomas = input("Sintomas: ")


    @classmethod
    def entrar(cls):
        print("=== Entrar ===")
        nome = input("Nome: ")
        cpf = input("CPF: ")
        """Aqui você poderia validar se o paciente existe no arquivo"""
        print(f"Bem-vindo(a), {nome}!")

   
   
    @classmethod
    def escolher_atendimento(cls):
        print("=== Escolher Atendimento ===")
        print("1. Ginecologista")
        print("2. Dentista")
        print("3. Clínico Geral")

        opcao = input("Escolha uma opção (1-3): ")

        if opcao == "1":
            print("Você escolheu atendimento com Ginecologista.")
        elif opcao == "2":
            print("Você escolheu atendimento com Dentista.")
        elif opcao == "3":
            print("Você escolheu atendimento com Clínico Geral.")
        else:
            print("opcao válida, sucesso!")

            def marcar_consulta(cls):
                print("=== Marcar consulta ===")
        nome = input("Nome: ")
        idade = int(input("Idade: "))
        cpf = input("CPF: ")
        sintomas = input("Sintomas: ")
    
        paciente = {
            "nome": nome,
            "idade": idade,
            "cpf": cpf,
            "sintomas": sintomas
        }
@classmethod
def sair_do_aplicativo(cls):
        print("=== Você saiu do aplicativo ===")

    
        if not os.path.exists(cls.__arquivo):
            with open(cls.__arquivo, "w", encoding="UTF-8") as f:
                json.dump([], f) # Se o arquivo não existe, vamos criar uma lista vazia dentro do json.dump 

        with open(cls.__arquivo, "r", encoding="UTF-8") as f:
            dados = json.load(f)
# Aqui ele vai ler os dados já existentes
        
        dados.append(Paciente)
# Aqui eu adiocei um novo paciente 
    
        with open(cls.__arquivo, "w", encoding="UTF-8") as f:
            json.dump(dados, f, ensure_ascii=False, indent=4)

        print("Paciente cadastrado com sucesso!")



@classmethod
def sair_do_aplicativo(cls):
        print("=== Você saiu do aplicativo ===")


# ===== MENU PRINCIPAL =====
if __name__ == "__main__":
    while True:
        print("\n=== Sistema de Pacientes ===")
        print("1. Cadastrar Paciente")
        print("2. Entrar")
        print("3. Escolher Atendimento")
        print("4. marcar_consulta")
        print("5. Sair do Aplicativo")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            Paciente.cadastrar()
        elif opcao == "2":
            Paciente.entrar()
        elif opcao=="3":
                Paciente.marcar_consulta()
                print("marcando consulta....")
        elif opcao =="4":
                 Paciente.Escolher_atendimento()
                 print("escolhendo atendimento....")
        elif opcao =="5":
                 Paciente.Sair()
                 print("saindo....")  
                 break         
        else:
                        print(" Seu cadastro foi feito✅, agora espre o dia da sua consulta ⚠")




