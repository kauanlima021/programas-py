# Programa 6.8 - Pilha de pratos (LIFO - Last in First Out)

prato = 5
pilha = list(range(1, prato + 1)) # [1,2,3,4,5]

while True:
    print(f"\nExistem {len(pilha)} pratos na pilha")
    print(f"Pilha atual: {pilha}")
    print("Digite E para empilhar novo prato,")
    print("ou D para desempilhar. S para sair.")
    
    operação = input("Operação (E, D ou S): ")

    if operação == "D":
        if len(pilha) > 0:
            lavado = pilha.pop(-1) # O último a entrar é o primeiro a sair
            print(f"Prato {lavado} lavado")
        else:
            print("Pilha vazia! Nada para lavar.")
    elif operação == "E":
        prato += 1
        pilha.append(prato)
    elif operação == "S":
        break
    else: 
        print("Operação inválida! Digite apenas E, D ou S!")