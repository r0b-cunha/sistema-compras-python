produtos = []

def imprimir_fatura(lista):
    print("\n--- A sua Lista de Compras ---")
    total = 0 
    
    for item in lista:
        print(f"- Produto: {item['nome']} | Preço: R$ {item['preco']:.2f}")
        total += item['preco'] 
        
    print(f"\nO total da lista é R$ {total:.2f}")
    
    return total

def guardar_ficheiro(produtos, total):
    print("\nA guardar a lista num ficheiro...")

    with open("minha_lista.txt", "w", encoding="utf-8") as ficheiro:
        ficheiro.write("--- Lista de Compras ---\n")
    
        for item in produtos:
            ficheiro.write(f"- Produto: {item['nome']} | Preco: R$ {item['preco']:.2f}\n")
    
        ficheiro.write(f"\nTotal da lista: R$ {total:.2f}\n")

    print("Sucesso! Verifica a pasta do teu VS Code, o ficheiro 'minha_lista.txt' foi criado!")

#Aqui começa a lista de compras
while True:
    nome = input("Digite o nome de um produto ou digite 'sair' para sair do programa: ")

    if nome.lower() == "sair":
        print("A preparar a sua lista...\n")
        break

    preco_txt = input(f"Qual é o preço do(a) {nome}? ")

    try:
        preco = float(preco_txt)
    
    except ValueError:
        print("Valor inválido, digite apenas números utilizando o ponto no lugar da virgula")
        continue

    produto_atual = {
        "nome": nome,
        "preco": preco
    }

    produtos.append(produto_atual)

valor_total = imprimir_fatura(produtos)
guardar_ficheiro(produtos, valor_total)