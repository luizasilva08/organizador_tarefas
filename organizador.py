tarefas = []

def adicionar(tarefa):
    tarefas.append(tarefa)
    print(f'Tarefa "{tarefa}" adicionada!')

def visualizar():
    if len(tarefas)==0:
        print('Sua lista de tarefas está vazia.')
    else:
        print(f'Suas tarefas: ')
        for i, tarefa in enumerate(tarefas, 1):
            print(f'{i}ª: {tarefa}')

def remover(indice):
    try:
        removida = tarefas.pop(indice-1)
        print(f'Tarefa {removida} removida!')

    except:
        print('Número inválido.')

def menu():
    print("\nMenu:")
    print("1. Adicionar tarefa")
    print("2. Visualizar tarefas")
    print("3. Remover tarefa")
    print("4. Sair")

while True:
        menu()
        opcao = input("Escolha uma opção (1-4): ")
        if opcao == "1":
            nova = input("Digite a tarefa: ")
            adicionar(nova)
        elif opcao == "2":
            visualizar()
        elif opcao == "3":
            visualizar()
            if tarefas:
                num = int(input("Digite o número da tarefa a remover: "))
                remover(num)
        elif opcao == "4":
            print("Saindo do programa...")
            break
        else:
            print("Opção inválida! Tente novamente.")

