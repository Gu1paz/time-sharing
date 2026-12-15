clock = int(input("Clock do processador (ms): "))
duracao1 = int(input("Duração do Job 1 (ms): "))
duracao2 = int(input("Duração do Job 2 (ms): "))

if clock <= 0 or duracao1 <= 0 or duracao2 <= 0:
    print("Todos os valores devem ser maiores que zero.")
else:
    falta1 = duracao1 
    falta2 = duracao2
    tempo = 0          

    print("\n--- Início da execução ---")

    while falta1 > 0 or falta2 > 0:
        if falta1 > 0:
            passo = clock
            if falta1 < clock:
                passo = falta1  
            falta1 = falta1 - passo
            tempo = tempo + passo
            if falta1 == 0:
                print("Tempo", tempo, "ms - Job 1 usou a CPU por", passo, "ms e TERMINOU")
            else:
                print("Tempo", tempo, "ms - Job 1 usou a CPU por", passo, "ms. Falta:", falta1, "ms")

    
        if falta2 > 0:
            passo = clock
            if falta2 < clock:
                passo = falta2
            falta2 = falta2 - passo
            tempo = tempo + passo
            if falta2 == 0:
                print("Tempo", tempo, "ms - Job 2 usou a CPU por", passo, "ms e TERMINOU")
            else:
                print("Tempo", tempo, "ms - Job 2 usou a CPU por", passo, "ms. Falta:", falta2, "ms")

    print("--- Fim da execução. Tempo total:", tempo, "ms ---")