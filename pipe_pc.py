import os
import sys
import random

TAM_MSG = 20

def eh_primo(n):
    if n <= 1: return False
    if n % 2 == 0 and n > 2: return False
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0: return False
    return True

def main():
    if len(sys.argv) != 2:
        print(f"Uso: python3 {sys.argv[0]} <qtd_numeros>")
        sys.exit(1)

    total_gerar = int(sys.argv[1])
    
    # Cria o anonymous pipe (r = leitura, w = escrita)
    r, w = os.pipe()
    
    # Duplica o processo
    pid = os.fork()

    if pid > 0:
        # PRODUTOR (Processo Pai)
        os.close(r) # Pai não lê do pipe
        N = 1
        for _ in range(total_gerar):
            N += random.randint(1, 100)
            # Formata para ter exatamente 20 bytes (preenche com espaços)
            msg = f"{N:<20}".encode('utf-8')
            os.write(w, msg)
        
        # Envia zero para terminar
        os.write(w, f"{0:<20}".encode('utf-8'))
        os.close(w)
        os.wait() # Aguarda filho terminar

    else:
        # CONSUMIDOR (Processo Filho)
        os.close(w) # Filho não escreve no pipe
        while True:
            # Lê blocos exatos de 20 bytes
            dados = os.read(r, TAM_MSG)
            if not dados:
                break
            
            recebido = int(dados.decode('utf-8').strip())
            if recebido == 0:
                print("[Consumidor] Recebi 0. Encerrando.")
                break
            
            status = "PRIMO" if eh_primo(recebido) else "NAO PRIMO"
            print(f"[Consumidor] Recebeu: {recebido} -> {status}")
            
        os.close(r)

if __name__ == "__main__":
    main()