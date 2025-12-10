# MATHEUS INACIO CRUZ SOUZA E JUAN SANTOS BISPO

import os 
os.system("cls")
from dataclasses import dataclass
import time
#configuraçoes
NUMEROS_AVIOES = 4
MAXIMO_RESERVAS = 20


vetor_avioes = [""] * NUMEROS_AVIOES
vetor_assentos = [0] * NUMEROS_AVIOES
lista_reservas = []

@dataclass




class Reserva:
    numero_aviao:str
    nome_passageiro:str

def buscar_indice_aviao(numero_aviao):
    numero_buscar = numero_aviao.upper()

    if numero_buscar in vetor_avioes and numero_buscar != "":
        return vetor_avioes.index(numero_buscar)
    return -1


def verificar_sistema_iniciado():
    if vetor_avioes[0] == "":
        print("\n E necessario registrar os avioes primeiro: ")
        return False
    return True


#FUNÇOES DO MENU 

def registrar_avioes():
    print("\n---- Registrar Avioes-----")
    print(f" informe o numero dos {NUMEROS_AVIOES} avioes da frota.")
    
    for i in range(NUMEROS_AVIOES):
        while True:
            numero = input(f"Aviao {i+1}: ")

            if not numero:
                print("O NUMERO DO AVIAO NAO PODE SER VAZIO.")
            elif numero in vetor_avioes:
                print("ESTE AVIAO JA FOI REGISTRADO. TENTE OUTRO NUMERO.")
            else:
                vetor_avioes[i] = numero
                break


    print("\n avioes registrado!")


def registrar_assentos():
    if not verificar_sistema_iniciado():
        return

    print("\n---- Registrar assentos-----")

    for i in range(NUMEROS_AVIOES):
        aviao_atual = vetor_avioes [i]
        while True:
            try:
                quantidade = int(input(f"quantidade de assentos para o aviao {aviao_atual}: "))
                if quantidade >= 0:
                    vetor_assentos[i] = quantidade
                    break
                else:
                    print("A quantidade nao pode negativa.")
            except ValueError:
                print("DIGITE APENAS NUMERO INTEIROS.")
    print("\n Assentos registrados!")



def reservar_passagem():
    print("\n---- Reserva Passagem ---- ")

    #validaçao do limite global

    if len(lista_reservas) >= MAXIMO_RESERVAS:

        print(f"TENTE DE NOVO LIMETE MAXI DE {MAXIMO_RESERVAS} RESERVAS ATINGIDO.")
        return
    if not verificar_sistema_iniciado():
        return
    
    #1. solicitar aviao

    numero_aviao = input("infrome o numero do aviao: ")
    indice = buscar_indice_aviao(numero_aviao)

    #validaçao de existencia

    if indice == -1:
        print("ESTE AVIAO NAO EXISTE!")
        return
    
    #validaçao de vagas

    if vetor_assentos[indice] <= 0:
        print("nao ha assentos disponiveis para este aviao!")
        return
    
    #solicitar passageiro

    nome_passageiro = input("informe o nome do passageiro: ")

    if not nome_passageiro:
        print("NOME INVALIDO.")

        return
    
    #confirmar reserva

    nova_reserva = Reserva(numero_aviao=numero_aviao,nome_passageiro=nome_passageiro)
    lista_reservas.append(nova_reserva)

    #Atualizar vetor de assentos 
    vetor_assentos[indice] -= 1
    print("RESERVA REALIZADA COM SUCESSO!")
    print(f"Assentos restantes no aviao{numero_aviao}: {vetor_assentos[indice]}")

def consultar_por_aviao():
    print("\n--- Consulta por aviao ---")

    if not verificar_sistema_iniciado():
        return

    numero_aviao = input("informe o numero do aviao: ")

    if buscar_indice_aviao(numero_aviao) == -1:
        print("Este aviao nao existe!")
        return
    print(f"\nLista de passageiros do aviao{numero_aviao}: ")

    encontrou = False
    for reserva in lista_reservas:
        if reserva.numero_aviao == numero_aviao:
            print(f"--{reserva.nome_passageiro}")
            encontrou = True

    if not encontrou:
        print("nao ha reservas realizadas para este aviao! ")


def consultar_por_passageiro():
    print("\n------ Consulta por passageiro ----- ")

    if not lista_reservas:
        print("NAO HA NENHUMA RESERVA NO SISTEMA.")
        return
    
    nome_busca = input("informe o nome do passageiro: ")
    print(f"\nVoos encontrados para passageiros: ")

    encontrou = False
    for reserva in lista_reservas:
        if reserva.nome_passageiro.lower() == nome_busca:
            print(f"- Aviao: {reserva.numero_aviao}")
            encontrou = True

    if not encontrou:
        print("NAO HA RESERVAS REALIZADAS PARA ESTE PASSAGEIRO!")


while True:
    print("""
============================================
   SISTEMA DE GESTAO - SWEET FLIGHT
============================================
1. Registrar Avioes
2. Registrar Assentos
3. Reservar Passagem
4. Consultar por Aviao
5. Consultar por Passageiro
6. Encerrar
============================================
Status: {}/{} Reservas utilizadas.
""".format(len(lista_reservas), MAXIMO_RESERVAS))
    
    try:
        opcao = int(input("Escolha uma opcao: "))
    except ValueError:
        print("\n[ERRO] Digite um numero valido.")
        time.sleep(2)
        os.system("cls  || clear")
        continue 

    match opcao:
        case 1:
            registrar_avioes()
        case 2:
            registrar_assentos()
        case 3:
            reservar_passagem()
        case 4:
            consultar_por_aviao()
        case 5:
            consultar_por_passageiro()
        case 6:
            print("\nEncerrando sistema ...") 
            break
        case _:
            print("\n[ERRO] Opcao invalida. ")
    # Pausa para leitura
    if opcao != 6:
        time.sleep(3)
        os.system("cls || clear")        



    
    