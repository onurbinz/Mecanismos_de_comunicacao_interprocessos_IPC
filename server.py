import socket

PORTA = 8080
TAM_MSG = 20

def eh_primo(n):
    if n <= 1: return False
    if n % 2 == 0 and n > 2: return False
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0: return False
    return True

def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind(('0.0.0.0', PORTA))
    server.listen(1)
    
    print(f"[Servidor/Consumidor] Aguardando conexão na porta {PORTA}...")
    conn, addr = server.accept()
    print(f"[Servidor/Consumidor] Produtor conectado de {addr}!")

    while True:
        dados = conn.recv(TAM_MSG)
        if not dados:
            break
        
        numero = int(dados.decode('utf-8').strip())
        if numero == 0:
            print("[Servidor] Recebi 0. Encerrando conexão.")
            break
            
        primo = 1 if eh_primo(numero) else 0
        resposta = f"{primo:<20}".encode('utf-8')
        conn.sendall(resposta)

    conn.close()
    server.close()

if __name__ == "__main__":
    main()