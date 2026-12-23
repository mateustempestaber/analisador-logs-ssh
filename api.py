from fastapi import FastAPI, UploadFile
from analisador import contar_falhas_em_linhas, LIMITE_SUSPEITO

app = FastAPI(title="Analisador de logs SSH")

@app.get("/")
def status():
    return {"status": "ok"}

@app.post("/analisar")
async def analisar(arquivo: UploadFile):
    conteudo = await arquivo.read()
    linhas = conteudo.decode("utf-8", errors="ignore").splitlines()
    falhas = contar_falhas_em_linhas(linhas)
    suspeitos = [ip for ip, qtd in falhas.items() if qtd >= LIMITE_SUSPEITO]
    return {
        "total_falhas": sum(falhas.values()),
        "falhas_por_ip": falhas,
        "suspeitos": suspeitos,
    }