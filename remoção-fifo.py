# Programa 6.7 - Simulação da fila de banco (FIFO - First in First Out)

último = 10
fila = list(range(1, último + 1)) # [1,2,3,4,5,6,7,8,9,10]

while True:
    print(f"\nExistem {len(fila)} clientes na fila")
    print(f"Fila atual: {fila}")
    print("Digite F para adicionar um cliente ao fim da fila,")
    print("ou A para realizar o antedimento. S para sair.")

    operação = input("Operação (F, A ou S): ")

    if operação == "A":
        if len(fila) > 0:
            atendido = fila.pop(0) # O primeiro a entrar é o primeiro a sair
            print(f"Cliente {atendido} atentido")
        else:
            print("Fila vazia! Ninguém para atender.")
            break
    elif operação == "F":
        último += 1
        fila.append(último)
    elif operação == "S":
        break
    else:
        print("Operação inválida! Digite apenas F, A ou S!")

