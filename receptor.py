import sys
import os
import signal
import time

executando = True

def tratador_sinais(sig, frame):
    global executando
    if sig == signal.SIGUSR1:
        print(f"\n[SINAL] Recebi SIGUSR1 (Sinal {sig})! Tudo operante.")
    elif sig == signal.SIGUSR2:
        print(f"\n[SINAL] Recebi SIGUSR2 (Sinal {sig})! Alerta recebido.")
    elif sig == signal.SIGINT:
        print(f"\n[SINAL] Recebi SIGINT (Sinal {sig}). Encerrando o programa graciosamente...")
        executando = False

def main():
    if len(sys.argv) != 2 or sys.argv[1] not in ["busy", "blocking"]:
        print(f"Uso: python3 {sys.argv[0]} <busy|blocking>")
        sys.exit(1)

    print(f"Receptor rodando. Meu PID é: {os.getpid()}")
    print("Envie sinais abrindo outro terminal e rodando:")
    print(f"python3 emissor.py {os.getpid()} 10   (Para SIGUSR1)")
    print(f"python3 emissor.py {os.getpid()} 12   (Para SIGUSR2)")

    # Registra os handlers (10 e 12 são USR1 e USR2 no Linux/Mac)
    signal.signal(signal.SIGUSR1, tratador_sinais)
    signal.signal(signal.SIGUSR2, tratador_sinais)
    signal.signal(signal.SIGINT, tratador_sinais) # Ctrl+C

    modo_busy = (sys.argv[1] == "busy")

    while executando:
        if modo_busy:
            pass # Busy wait: Loop infinito que consome muita CPU
        else:
            signal.pause() # Blocking wait: Dorme até um sinal chegar (0% CPU)

    print("Processo encerrado com sucesso.")

if __name__ == "__main__":
    main()