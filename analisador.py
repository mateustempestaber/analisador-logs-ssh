import sys

LIMITE_SUSPEITO = 3

def contar_falhas_em_linhas(linhas):
    falhas_por_ip = {}
    for linha in linhas:
        if "Failed password for" in linha:
            partes = linha.split()
            ip = partes[partes.index("from") + 1]
            falhas_por_ip[ip] = falhas_por_ip.get(ip, 0) + 1
    return falhas_por_ip

def contar_falhas(caminho):
    with open(caminho, encoding="utf-8") as log:
        return contar_falhas_em_linhas(log)

def montar_relatorio(falhas_por_ip):
    linhas = ["RELATORIO DE LOGINS FALHOS", "=" * 30]
    total = sum(falhas_por_ip.values())
    linhas.append(f"Total de falhas: {total}")
    linhas.append("")
    for ip, qtd in falhas_por_ip.items():
        alerta = "  <-- SUSPEITO" if qtd >= LIMITE_SUSPEITO else ""
        linhas.append(f"{ip}: {qtd} falhas{alerta}")
    return "\n".join(linhas)

def main():
    if len(sys.argv) > 1:
        caminho = sys.argv[1]
    else:
        caminho = "auth.log"

    try:
        falhas = contar_falhas(caminho)
    except FileNotFoundError:
        print(f"Erro: arquivo {caminho} nao encontrado.")
        return

    relatorio = montar_relatorio(falhas)
    print(relatorio)

    with open("relatorio.txt", "w", encoding="utf-8") as arquivo:
        arquivo.write(relatorio)
    print()
    print("Relatorio salvo em relatorio.txt")

if __name__ == "__main__":
    main()