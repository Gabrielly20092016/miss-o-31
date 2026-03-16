import random
import time

# função para gerar lista de clientes
def gerar_clientes():
    clientes = []
    c = random.randint(0, 100000)

    for i in range(c):
        lista_cliente = []
        t = random.randint(0, 1000)

        for j in range(t):
            v = round(random.uniform(0.00, 20000.00), 2)
            lista_cliente.append(v)

        clientes.append(lista_cliente)

    return clientes


# função para gerar transações
def gerar_transacoes(clientes):
    return clientes


# função para analisar transações
def analisar_transacoes(clientes):
    clientes_analisados = []

    for cliente in clientes:
        lista_valida = []
        contador = 0

        for transacao in cliente:

            if transacao <= 0:
                continue

            if transacao > 10000:
                print(f"Fraude detectada no cliente! Sistema interrompido por segurança. Valor encontrado: R$ {transacao}")
                break

            lista_valida.append(transacao)
            contador += 1

        clientes_analisados.append(lista_valida)

    return clientes_analisados


# função para imprimir transações
def imprimir_transacoes(clientes):
    numero_cliente = 1

    for cliente in clientes:
        print(f"Cliente {numero_cliente}: {cliente}")
        numero_cliente += 1


def main():
    inicio = time.perf_counter()

    clientes = gerar_clientes()
    clientes = gerar_transacoes(clientes)
    clientes_analisados = analisar_transacoes(clientes)
    imprimir_transacoes(clientes_analisados)

    fim = time.perf_counter()
    tempo_total = fim - inicio

    print(f"O programa demorou: {tempo_total:.4f} segundos")


main()

    
    