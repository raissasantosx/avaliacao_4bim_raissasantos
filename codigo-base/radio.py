def localizar(faixas, codigo):
    """Recebe o código exato. Devolva o registro ou None."""
    for faixa in faixas:
        if faixa["codigo"] == codigo:
            return faixa
    return None

def minutos_restantes(faixas):
    """O número atual do painel está errado. Corrija o cálculo."""
    minutos = 0
    for faixa in faixas:
        if not faixa["tocada"]:
            minuto = faixa["minutos"]
            minutos += minuto
    return minutos

def registrar(faixas, texto):
    """Recebe o texto digitado. Devolva vazio, inexistente, repetida ou ok."""
    texto = texto.strip().upper()
    if texto == "":
        return "vazio"
    
    faixa_existente = localizar(faixas, texto)

    if not faixa_existente:
        return "inexistente"
    
    if faixa_existente["tocada"]:
        return "repetida"
    
    faixa_existente["tocada"] = True
    return "ok"

# Explique sua decisão nos três espaços a seguir.
# 1. Trecho que distingue as duas gravações de “Maré”:
# O trecho que distingue as duas gravações é o código de cada dicionário.

# 2. Total após o primeiro envio e motivo:
# O total após o primeiro envio é de 6 minutos, pois registrei a faixa de código A7, ou seja, retirou 3 minutos dos 9 minutos totais do início.

# 3. Se a rádio marcasse a primeira gravação de mesmo título (faixa e conta):
# Seria marcada a faixa A7, pois vem primeiro na lista de faixas. 
# Sobrariam 6 minutos, a soma dos minutos de Vento Sul e de Maré(D8).
