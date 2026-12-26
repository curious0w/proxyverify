# Proxy Verify & ProxyList Builder

Ferramenta de linha de comando em Python para **coletar listas de proxies gratuitos** e **testar proxies** (individualmente ou em lote), removendo automaticamente os que não funcionam.

> Feito por Arthur Pereira (curious0w)

## Funcionalidades

- Gera uma lista de proxies gratuitos por protocolo (HTTP, HTTPS, SOCKS4 e SOCKS5), ordenada por latência, a partir da API do [proxmint.com](https://proxmint.com).
- Salva a lista em `proxies.txt` ou exibe os proxies no terminal.
- Testa um proxy específico informado pelo usuário.
- Testa uma lista de proxies a partir de um arquivo, mantendo apenas os que respondem e sobrescrevendo o arquivo com a lista limpa.

## Requisitos

- Python 3.6 ou superior
- [curl](https://curl.se/) instalado e disponível no `PATH`
- Biblioteca `requests` (listada no código, mas não é usada atualmente; pode ser removida)

Instalação da dependência, se necessário:

```bash
pip install requests
```

## Como usar

Execute o script:

```bash
python main.py
```

O menu principal aparece:

```
Bem-vindo! Escolha uma opção:
1. Testar proxy
2. Criar proxylist
3. Sair
```

### 1. Testar proxy

Escolha entre:

- **Testar proxy específico**: informe o proxy no formato `protocolo://ip:porta`, por exemplo `socks5://127.0.0.1:1080`.
- **Testar lista de proxies**: informe o caminho do arquivo de proxies (um por linha, no formato `protocolo://ip:porta`). Os proxies que não funcionarem são removidos do arquivo.

### 2. Criar proxylist

Escolha o protocolo desejado (HTTP, HTTPS, SOCKS4 ou SOCKS5). Em seguida:

- **Salvar**: gera o arquivo `proxies.txt` no diretório atual, com linhas no formato `protocolo://ip:porta`.
- **Não salvar**: exibe os proxies no terminal.

### 3. Sair

Encerra o programa.

## Exemplo de arquivo gerado

```
http://203.0.113.10:8080
http://198.51.100.22:3128
```

## Observações importantes

- **Proxies gratuitos são instáveis.** A maioria pode estar offline ou ser lenta, e alguns podem registrar o tráfego. Não use para dados sensíveis.
- A lista coletada depende da disponibilidade da API do proxmint.com. Se o serviço mudar ou sair do ar, a opção 2 deixará de funcionar.
- O teste de proxy usa `https://ipify.org` (opção 2) e `https://api.ipify.org` (opção 1). Uma URL é apenas um ponto de verificação; ambas retornam o IP público quando o proxy funciona.
- O arquivo de lista é **sobrescrito** durante a limpeza. Faça uma cópia antes se precisar do original.

## Limitações conhecidas

- A função de teste de proxy específico verifica apenas o código de retorno do `curl` (`check=True` gera exceção se o proxy falhar). Em caso de erro, o programa pode encerrar em vez de exibir a mensagem de falha.
- Os blocos de cada protocolo na função `opção2()` estão duplicados; uma versão refatorada poderia usar um único fluxo com o protocolo escolhido.
- A chamada recursiva a `menu()` dentro de `opção2()` e `testar_proxy()` acumula chamadas na pilha, o que não é um problema para uso normal, mas seria mais limpo retornar ao laço principal.
- Na opção "Não salvar", o `input("Pressione Enter...")` está dentro do `for`, então o usuário precisa confirmar a cada proxy listado.
- O uso de `exit()` depende do módulo `site`; `sys.exit()` é a forma recomendada.

## Estrutura do projeto

```
proxyverify/
└── main.py      # código principal
```

## Licença

Uso livre para fins de estudo. Adicione uma licença se for publicar o projeto.
