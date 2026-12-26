#feito por Arthur Pereira - curious0w
import requests
import time
import subprocess
import json

def opção2():
    print("selecione qual protocolo deseja utilizar:")
    print("1. HTTP")
    print("2. HTTPS")
    print("3. SOCKS4")
    print("4. SOCKS5")
    escolha = input("digite o número da opção desejada: ")

    if escolha == "1":
        protocolo = "http"
        cmd = [
            "curl",
            "-s",
            f"https://proxmint.com/api/free-proxies?protocol={protocolo}&sort=latency"
        ]
        resultado = subprocess.run(cmd, capture_output=True, text=True, check=True)
        dados = json.loads(resultado.stdout)
        proxies = [f"{item['ip']}:{item['port']}" for item in dados.get("rows", [])]
        opn = input("Deseja salvar a lista de proxies? (s/n): ")
        if opn == "s":
            with open("proxies.txt", "w") as f:
                for p in proxies:
                    f.write(f"{protocolo}://{p}\n")
            print("Lista de proxies salva em proxies.txt.")
            input("Pressione Enter para continuar...")
            menu()
                
        else:
            print("Lista de proxies não salva.")
            for p in proxies:
                print(p)
                wait = input("Pressione Enter para continuar...")
                menu()

    elif escolha == "2":
        protocolo = "https"
        cmd = [
            "curl",
            "-s",
            f"https://proxmint.com/api/free-proxies?protocol={protocolo}&sort=latency"
        ]
        resultado = subprocess.run(cmd, capture_output=True, text=True, check=True)
        dados = json.loads(resultado.stdout)
        proxies = [f"{item['ip']}:{item['port']}" for item in dados.get("rows", [])]
        opn = input("Deseja salvar a lista de proxies? (s/n): ")
        if opn == "s":
            with open("proxies.txt", "w") as f:
                for p in proxies:
                    f.write(f"{protocolo}://{p}\n")
            print("Lista de proxies salva em proxies.txt.")
            input("Pressione Enter para continuar...")
            menu()
                
        else:
            print("Lista de proxies não salva.")
            for p in proxies:
                print(p)
                wait = input("Pressione Enter para continuar...")
                menu()

    elif escolha == "3":
        protocolo = "socks4"
        cmd = [
            "curl",
            "-s",
            f"https://proxmint.com/api/free-proxies?protocol={protocolo}&sort=latency"
        ]
        resultado = subprocess.run(cmd, capture_output=True, text=True, check=True)
        dados = json.loads(resultado.stdout)
        proxies = [f"{item['ip']}:{item['port']}" for item in dados.get("rows", [])]
        opn = input("Deseja salvar a lista de proxies? (s/n): ")
        if opn == "s":
            with open("proxies.txt", "w") as f:
                for p in proxies:
                    f.write(f"{protocolo}://{p}\n")
            print("Lista de proxies salva em proxies.txt.")
            input("Pressione Enter para continuar...")
            menu()
                
        else:
            print("Lista de proxies não salva.")
            for p in proxies:
                print(p)
                wait = input("Pressione Enter para continuar...")
                menu()

    elif escolha == "4":
        protocolo = "socks5"
        cmd = [
            "curl",
            "-s",
            f"https://proxmint.com/api/free-proxies?protocol={protocolo}&sort=latency"
        ]
        resultado = subprocess.run(cmd, capture_output=True, text=True, check=True)
        dados = json.loads(resultado.stdout)
        proxies = [f"{item['ip']}:{item['port']}" for item in dados.get("rows", [])]
        opn = input("Deseja salvar a lista de proxies? (s/n): ")
        if opn == "s":
            with open("proxies.txt", "w") as f:
                for p in proxies:
                    f.write(f"{protocolo}://{p}\n")
            print("Lista de proxies salva em proxies.txt.")
            input("Pressione Enter para continuar...")
            menu()
                
        else:
            print("Lista de proxies não salva.")
            for p in proxies:
                print(p)
                wait = input("Pressione Enter para continuar...")
                menu()        

    
    else:
        print("Opção inválida.")
        return None

    return protocolo, proxies

def testar_proxy(timeout=5):
    print("você deseja testar um proxy específico ou uma lista de proxies?")
    print("1. Testar proxy específico")
    print("2. Testar lista de proxies") 
    input_opcao = input("Digite o número da opção desejada: ")
    if input_opcao == "1":
        print("Digite o proxy que deseja testar (formato: protocolo://ip:porta):")
        proxy = input()
        cmd = [
            "curl",
            "-x",
            proxy,
            "-s",
            "https://api.ipify.org",
            "--max-time",
            str(timeout)

        ]
        resultado = subprocess.run(cmd, capture_output=True, text=True, check=True)
        print(f"Resultado para {proxy}:")
        if resultado.returncode == 0:
            print("Proxy funcionando!")
        else:
            print("Proxy não está funcionando.")

    elif input_opcao == "2":
        print("Digite o caminho para o arquivo de proxies (formato: protocolo://ip:porta):")
        arquivo = input().strip().strip('"')
        try:
            with open(arquivo, "r", encoding="utf-8") as f:
                proxies = [linha.strip() for linha in f if linha.strip()]
        except FileNotFoundError:
            print("Arquivo não encontrado.")
            return

        proxies_validos = []

        for proxy in proxies:
            cmd = [
                "curl",
                "-s",
                "-x",
                proxy,
                "https://ipify.org",
                "--max-time",
                str(timeout)
            ]

            resultado = subprocess.run(cmd, capture_output=True, text=True)
            print(f"Resultado para {proxy}:")
            if resultado.returncode == 0 and resultado.stdout.strip():
                proxies_validos.append(proxy)
            else:
                print("Proxy não está funcionando. (Removido)")

        with open(arquivo, "w", encoding="utf-8") as f:
            for proxy in proxies_validos:
                f.write(proxy + "\n")

        removidos = len(proxies) - len(proxies_validos)
        print(f"\nLimpeza concluída! {len(proxies_validos)} mantidos, {removidos} removidos.")
def menu():
    print("Bem-vindo! Escolha uma opção:")
    print("1. Testar proxy")
    print("2. Criar proxylist")
    print("3. Sair")
    escolha = input("digite o número da opção desejada: ")

    if escolha == "1":
        testar_proxy()
    elif escolha == "2":
        opção2()
    elif escolha == "3":
        print("Saindo...")
        exit()
    else:
        print("Opção inválida. Tente novamente.")
        menu()

menu()