import sys
import os

def main():
    if len(sys.argv) != 3:
        print(f"Uso: python3 {sys.argv[0]} <PID> <SINAL>")
        sys.exit(1)

    pid = int(sys.argv[1])
    sig = int(sys.argv[2])

    try:
        # Envia o sinal usando a system call nativa do SO
        os.kill(pid, sig)
        print(f"Sinal {sig} enviado com sucesso para o PID {pid}.")
    except ProcessLookupError:
        print(f"Erro: O processo de PID {pid} não existe.")
    except PermissionError:
        print(f"Erro: Sem permissão para enviar sinal ao processo {pid}.")

if __name__ == "__main__":
    main()