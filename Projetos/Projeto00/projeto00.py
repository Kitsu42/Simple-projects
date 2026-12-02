import os,sys, locale

locale.setlocale(locale.LC_ALL, 'pt_BR.UTF-8')

def func_0():
    os.system('cls' if os.name == 'nt' else 'clear')
    sys.exit(0)

def func_1():
    os.system('cls' if os.name == 'nt' else 'clear')

    num = input("Informe um numero: ")
    valorNum = locale.atof(num)

    if valorNum % 1 == 0:
        tipo = ("inteiro")
        vtipo = True
    else:
        tipo = ("decimal")
        vtipo = False
    if valorNum % 2 == 0:
        paridade = ("par")
        vparidade = True
    else:
        paridade = ("impar")
        vparidade = False

    if vtipo == True:
        valorNum = int(valorNum)
        if valorNum != 0 and valorNum != 1 and valorNum != 2:
            for i in range (2, valorNum):
                if valorNum % i == 0:
                    primaridade = ("saporra não é primo")
                    vprimaridade = False
                    break
                else:
                    primaridade = ("é primo")
                    vprimaridade = True
        else:
          primaridade = ("saporra não é primo")
          vprimaridade = False  
    else:
        primaridade = ("saporra não é primo")
        vprimaridade = False

    

    print(f"tipo: {tipo}\nparidade: {paridade}\nprimo: {primaridade}")

    menuReturn()

def func_2(): print("Opção 2")
def func_3(): print("Opção 3")
def func_4(): print("Opção 4")
def func_5():
    print("Esse sistema funfiona em Português brasil então a , define casas decimais")
    menuReturn()

def menu():
    opcoes = [func_0,func_1, func_2, func_3, func_4, func_5]
    print("================================\n       SYSTEM INSPECTOR         \n================================")
    index = int(input("O que deseja?\n1-Verificar número\n2-Analisar texto\n3-Calcular estatísticas\n4-Gerar relatório\n5-Info\n0-exit\n"))
    opcoes[index]()   
def menuReturn():
    menuReload = int(input("\n\nretornar ao menu ou sair?\n0 = sair\n1 = menu\n"))
    if menuReload == 1:
        os.system('cls' if os.name == 'nt' else 'clear')
        menu()
    else:
        func_0()
menu()