
def menu():
    while True:
        print("""
          #===========MENU==========#
          1- Cadastrar 
          2- Entrar
          3- Marcar consulta 
          4- Escolher atendimento 
          5- Sair 
          """)

        op = input("Escolha uma opção: ")

        if op == "1":
            print("Cadastrando....")

        elif op == "2":
            print("Entrando depois de já cadastrado....")

        elif op == "3":
            print("Escolhendo atendimento na UBS...")

        elif op == "4":
            print("Consulta marcada....")
     
        elif op == "5":
            print("Saindo do aplicativo....")

            break 

        else:

            print("Opção válida.")

menu() 

        #se for a opção 1 vai cadastrar, mas para isso acontecer temos que criar um outro metodo, e a mesma lógica serve para todas as outras opções!
        #5 vai indicar sair do programa e vamos adicionar o break 
        #break interrompe a instrutura de repetição 
        #mas para interromper vamos selecionar todas as linhas e  dar um tab, e vamos escrever lá em cima while true: e embaixo do print colocar break.
        #na condicional vamos usar o if e a string, e por mais que seja numero vamos colocar entre-aspas
        # O menu vazio vai chamar a funcão MENU que está lá em cima em def!
        # Eu não consegui colocar o emoji pq eu esqueci como que faz e eu pesquisei mas não consegui!!!
        # Peguei a estrutra do código usado em sala de aula. 
         # Finaliza o programa

         
                    
