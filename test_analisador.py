from analisador import contar_falhas, montar_relatorio

def test_conta_falhas_do_log_de_exemplo():
    falhas = contar_falhas("exemplo_auth.log")
    assert falhas == {"192.168.1.44": 6}

def test_marca_ip_suspeito():
    relatorio = montar_relatorio({"10.0.0.1": 3})
    assert "SUSPEITO" in relatorio

def test_nao_marca_ip_abaixo_do_limite():
    relatorio = montar_relatorio({"10.0.0.2": 2})
    assert "SUSPEITO" not in relatorio