clock = int(input("Clock do processador (ms): "))
while clock <= 0:
    print("O clock deve ser maior que zero.")
    clock = int(input("Clock do processador (ms): "))

quantidade = int(input("Quantidade de jobs: "))
while quantidade <= 0:
    print("A quantidade deve ser maior que zero.")
    quantidade = int(input("Quantidade de jobs: "))

faltas = []  
for i in range(quantidade):
    duracao = int(input("Duração do Job " + str(i + 1) + " (ms): "))
    while duracao <= 0:
        print("A duração deve ser maior que zero.")
        duracao = int(input("Duração do Job " + str(i + 1) + " (ms): "))
    faltas.append(duracao)

tempo = 0                 
restantes = quantidade    
rodada = 1

print("\n--- Início da execução ---")

while restantes > 0:
    print("\nRodada", rodada)

    for i in range(quantidade):
        if faltas[i] > 0: 
            passo = clock
            if faltas[i] < clock:
                passo = faltas[i]  
            faltas[i] = faltas[i] - passo
            tempo = tempo + passo

            if faltas[i] == 0:
                print("Tempo", tempo, "ms - Job", i + 1, "usou a CPU por", passo, "ms e TERMINOU")
                restantes = restantes - 1
            else:
                print("Tempo", tempo, "ms - Job", i + 1, "usou a CPU por", passo, "ms. Falta:", faltas[i], "ms")

    rodada = rodada + 1

print("\n--- Fim da execução. Tempo total:", tempo, "ms ---")