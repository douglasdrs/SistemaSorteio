#aqui utilizo um import para gerar uma opção aleatória, para o sortio.
import random

#aqui crio funções para imprimir mensagens em cores diferentes, para destacar as informações no terminal.
def print_red(texto):
    print("\033[31m" + texto + "\033[0m")

def print_green(texto):
    print("\033[32m" + texto + "\033[0m")

def print_blue(texto):
    print("\033[34m" + texto + "\033[0m")

#aqui crio um loop infinito para permitir que o usuário realize múltiplos sorteios sem precisar reiniciar o programa.
while True:
    print_red("______________________________________________________________________")
    print_green("Bem-vindo ao Sistema de Sorteio da Empresa!")
    print_red("______________________________________________________________________")

    #aqui solicito ao usuário que informe os participantes do sorteio, separados por vírgula, e armazeno essa informação em uma variável.
    print_red("Informe o nome dos participantes do sorteio (separados por vírgula):\n")
    participantes = input()
   

    #aqui crio uma lista a partir da string de participantes, removendo espaços em branco, e utilizo a função random.choice para sortear um participante aleatório da lista.
    lista = [x.strip() for x in participantes.split(",")]
    
    if not lista:
        print_red("Nenhum participante informado. Por favor, tente novamente.")
        continue 
    
    sorteado = random.choice(lista)

    #aqui exibo o resultado do sorteio em azul para destacar o nome do participante sorteado, e pergunto ao usuário se deseja realizar outro sorteio, utilizando as funções de cores para destacar as mensagens.
    print_blue("O participante sorteado é: " + sorteado)
    print_red("_________________________________________________________________________")

    print_green("Deseja realizar outro sorteio? (s/n): ")
    resposta = input().lower()
    if resposta != 's':
        print_red("Obrigado por usar o Sistema de Sorteio da Empresa! Até a próxima!")
        break
    else:
        print_red("Reiniciando o sistema de sorteio...")




