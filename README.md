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

## Arquivos

- `analisador.py`: o script
- `exemplo_auth.log`: log de exemplo com 6 tentativas falhas, gerado no meu lab
- `.gitignore`: impede que o log real do servidor e o relatório gerado sejam enviados ao GitHub

O projeto foi versionado com Git e publicado no GitHub por mim (`git init`, `add`, `commit`, `remote`, `push`).

## Próximos passos

- Receber o caminho do log e o limite de suspeita como argumentos na linha de comando
- Mostrar os usuários tentados por cada IP
- Rodar o script dentro de um container Docker
