# 1. **Crie uma função `exibir_cardapio()`:** Esta função deve criar o dicionário do cardápio e usar um loop `for` para imprimi-lo na tela.
# 2. **Crie uma função `receber_pedido()`:** Esta função deve conter o loop `while` que recebe os sabores do cliente e os armazena em uma lista. Ela deve **retornar** a lista de pedidos.
# 3. **Crie uma função `calcular_total()`:** Esta função deve receber a lista de pedidos e o dicionário do cardápio como **parâmetros**. Ela deve calcular o valor total e **retornar** o resultado.
# 4. **Execute o fluxo:** No código principal, chame as funções na ordem correta para simular o processo de pedido: `exibir_cardapio()`, `receber_pedido()`, `calcular_total()` e, por fim, imprima o total final.

#Criação da função exibir_cardapio()
def exibir_cardapio():
    cardapio = {
    "Mussarela":30.79,
    "Calabresa":32.47,
    "Pepperoni":34.90,
    "Quatro Queijos":37.55,
    "Frango Com Catupiry":41.74
        }
    for pizza, preco in cardapio.items():
        print(f"{pizza} R${preco:.2f}")
    return cardapio
#Criação da função receber_pedido()
def receber_pedido(cardapio):
    pedido=[]
    while True:
        sabor_escolhido = input("Insira o sabor(digite 'sair' para encerrar): ")
        if sabor_escolhido.title() in cardapio:
            pedido.append(sabor_escolhido.title())
            print(f"{sabor_escolhido.title()} adicionado ao pedido!")
        elif sabor_escolhido.lower() == 'sair':
            print("Saindo...")
            break
        else: 
            print("Sabor não encontrado. Tente novamente")
    return pedido

#Criação da função calcular_total()
def calcular_total(pedido,cardapio):
    total=0
    for sabor in pedido:
        total += cardapio[sabor]
    return total

#Criação da função main()
def main():
    vazio =[]
    print("---- CARDÁPIO ----")
    cardapio=exibir_cardapio()
    print("------------------")
    pedido=receber_pedido(cardapio)
    total= calcular_total(pedido,cardapio)
    print("------ Resumo do pedido ------")
    if pedido == vazio:
        print("Nenhum pedido foi feito")
    else:
        for pizza in pedido:
            print(f" {pizza} - R${cardapio[pizza]:.2f}")
        print(f"Total a pagar R$ {total:.2f}")
    print("------------------------------")

#Executar o programa
main()


