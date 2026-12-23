# Analisador de logs SSH

Script em Python que lê um `auth.log` do Linux, conta as tentativas de login SSH que falharam por IP e gera um relatório, marcando os IPs suspeitos.

Faz parte do meu laboratório pessoal. Ele automatiza a investigação que fiz manualmente no [Lab SOC 01](https://github.com/mateustempestaber/lab-soc-01-ssh-bruteforce).

## O que ele faz

1. Lê o arquivo de log linha por linha
2. Filtra as tentativas de login que falharam (`Failed password for`)
3. Extrai o IP de origem de cada tentativa
4. Conta as falhas por IP
5. Marca como **SUSPEITO** todo IP com 3 falhas ou mais
6. Mostra o relatório na tela e salva em `relatorio.txt`

## Como usar

Requisitos: Python 3.

```bash
git clone https://github.com/mateustempestaber/analisador-logs-ssh.git
cd analisador-logs-ssh
cp exemplo_auth.log auth.log
python analisador.py
```

Para analisar um log real de um servidor Linux, copie o `/var/log/auth.log` do servidor para a pasta do projeto com o nome `auth.log`.

## Como usar com Docker

Requisitos: Docker. Não precisa ter Python instalado, porque a imagem já traz o Python.

Construir a imagem:

```bash
git clone https://github.com/mateustempestaber/analisador-logs-ssh.git
cd analisador-logs-ssh
docker build -t analisador-logs .
```

Rodar com o log de exemplo que vai dentro da imagem:

```bash
docker run --rm analisador-logs
```

Rodar com um log real, usando um volume. A pasta atual do PC é ligada ao `/app` do container: ele lê o `auth.log` da pasta e o `relatorio.txt` é salvo nela.

```bash
# PowerShell
docker run --rm -v "${PWD}:/app" analisador-logs

# Linux / Git Bash
docker run --rm -v "$(pwd):/app" analisador-logs
```

| Parte | O que faz |
|---|---|
| `build -t analisador-logs .` | Cria a imagem a partir do `Dockerfile` da pasta atual e dá o nome `analisador-logs` |
| `run` | Cria um container a partir da imagem e roda o `CMD` (`python analisador.py`) |
| `--rm` | Apaga o container quando o script termina (a imagem continua) |
| `-v pasta_do_PC:/app` | Liga uma pasta do PC à pasta `/app` do container |

O `Dockerfile` usa a imagem oficial `python:3.12-slim` como base, copia o script e o log de exemplo para `/app` e define o comando que roda quando o container inicia.

## Exemplo de saída

```
RELATORIO DE LOGINS FALHOS
==============================
Total de falhas: 6

192.168.1.44: 6 falhas  <-- SUSPEITO

Relatorio salvo em relatorio.txt
```

## Como o código está organizado

| Função | O que faz |
|---|---|
| `contar_falhas(caminho)` | Lê o log e devolve um dicionário `{ip: quantidade}` |
| `montar_relatorio(falhas_por_ip)` | Monta o texto do relatório e marca os IPs suspeitos |
| `main()` | Junta tudo, trata o erro de arquivo inexistente e salva o relatório |

## Problema que encontrei

Na primeira versão, filtrando só por `"Failed password"`, o script quebrou com:

```
ValueError: list.index(x): x not in list
```

**Causa:** o `sudo` registra no `auth.log` os comandos executados. Quando rodei `sudo grep "Failed password" ...` no servidor, essa linha também passou a conter "Failed password", mas não tinha a palavra `from` (não era um login). A mesma linha fazia a contagem da versão anterior dar 7 em vez de 6.

**Correção:** filtrar por `"Failed password for"`, texto que só aparece em tentativas de login reais.

## Problemas que encontrei no Docker

**`pull access denied for analisador-logs, repository does not exist`:** rodei o `docker run` antes do `docker build`. Como a imagem não existia no PC, o Docker tentou baixá-la do Docker Hub, onde ela não existe. A solução foi construir a imagem antes com `docker build`.

**O `relatorio.txt` não aparecia na pasta:** sem volume, o relatório é salvo dentro do container, e o `--rm` apaga o container quando o script termina. Com `-v`, o relatório passou a ser salvo na pasta do PC.

## Arquivos

- `analisador.py`: o script
- `exemplo_auth.log`: log de exemplo com 6 tentativas falhas, gerado no meu lab
- `Dockerfile`: receita da imagem Docker do analisador
- `.gitignore`: impede que o log real do servidor e o relatório gerado sejam enviados ao GitHub

O projeto foi versionado com Git e publicado no GitHub por mim (`git init`, `add`, `commit`, `remote`, `push`). Também empacotei o analisador em uma imagem Docker e testei rodando com e sem volume.

## Próximos passos

- Receber o caminho do log e o limite de suspeita como argumentos na linha de comando
- Mostrar os usuários tentados por cada IP
- Publicar a imagem no Docker Hub
