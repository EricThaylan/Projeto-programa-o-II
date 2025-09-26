# Objetivo da atividade:
# Desenvolver um programa que utilize programação orientada a objetos e manipulação de arquivo.
# Requisitos:
# 1. O trabalho deverá ser feito em dupla. Ambos membros da equipe deverão participar da construção do
# projeto.
# 2. O programa deve apresentar um menu no terminal de acordo sua criatividade:
# Exemplo:
# 1. Cadastrar cliente
# 2. Criar conta (corrente ou poupança)
# 3. Realizar depósito
# 4. Realizar saque
# 0. Sair
# 3. As informações deverão ser persistidas em arquivos do tipo .json
# 4. O programa deverá fazer uso do paradigma de programação orientada a objetos. Portanto as classes do
# programa deverão ser organizadas em seus respectivos módulos.
# 5. O menu deverá ser criado no arquivo main.py, sendo exclusivamente responsável por essa funcionalidade.
# 6. Deverão ser criados métodos estáticos ou métodos da classe para funções de uso geral ou mesmo de uso
# comum entre classes.
# 7. Métodos estáticos devem ter docstring para documentação de sua funcionalidade.

# from UBS import Paciente 


# def modelo():

#         while True:
            
#             print("""
#             #===========(●'◡'●)MENU(●'◡'●)==========#
#             1- Cadastrar 
#             2- Entrar
#             3- Marcar_consulta 
#             4- Escolher_atendimento 
#             5- Sair 
#             """)
#             op = input()
#             if op == "1":
#                 Paciente.cadastrar()
#                 print("cadastrando....")

#             elif op =="2":
#                 Paciente.entrar()
#                 print("entrando....")
                

#             elif op =="3":
#                 Paciente.marcar_consulta()
#                 print("marcando consulta....")
            
#             elif op =="4":
#                  Paciente.Escolher_atendimento()
#                  print("escolhendo atendimento....")

#             elif op =="5":
#                  Paciente.Sair()
#                  print("saindo....")
            
#             else:
#                         print(" Seu cadastro foi feito✅, agora espre o dia da sua consulta ⚠")

# if __name__ == "__main__":
#         modelo()


from UBS import Paciente

def modelo():
    while True:
        print("""
        #===========(●'◡'●) MENU (●'◡'●)===========#
        1 - Cadastrar
        2 - Entrar
        3 - Marcar consulta
        4 - Escolher atendimento
        5 - Sair
        """)
        
        op = input("Escolha uma opção: ")

        if op == "1":
            Paciente.cadastrar()
            print("Cadastrando...")

        elif op == "2":
            Paciente.entrar()
            print("Entrando...")

        elif op == "3":
            Paciente.marcar_consulta()
            print("Marcando consulta...")

        elif op == "4":
            Paciente.escolher_atendimento()
            print("Escolhendo atendimento...")

        elif op == "5":
            Paciente.sair()
            print("Saindo...")
            break  # Finaliza o loop

        else:
            print("⚠ Opção válida. Tente novamente.")

if __name__ == "__main__":
    modelo()

    