import socket
import sys
import random

PORTA = 8080
TAM_MSG = 20

def main():
    if len(sys.argv) != 2:
        print(f"Uso: python3 {sys.argv[0]} <qtd_numeros>")
        sys.exit(1)

    total_gerar = int(sys.argv[1])
    
    cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        cliente.connect(('127.0.0.1', PORTA))
    except ConnectionRefusedError:
        print("Falha na conexão. O servidor está rodando?")
        sys.exit(1)

    N = 1
    for _ in range(total_gerar):
        N += random.randint(1, 100)
        
        # Envia
        msg_out = f"{N:<20}".encode('utf-8')
        cliente.sendall(msg_out)
        
        # Recebe (Bloqueante)
        dados_in = cliente.recv(TAM_MSG)
        eh_primo = int(dados_in.decode('utf-8').strip())
        
        status = "PRIMO" if eh_primo else "NAO PRIMO"
        print(f"[Produtor] Enviei: {N} | Resposta: {status}")

    # Encerra
    cliente.sendall(f"{0:<20}".encode('utf-8'))
    cliente.close()

if __name__ == "__main__":
    main()