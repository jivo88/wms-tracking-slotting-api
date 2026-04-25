import random

def gerar_endereco(zona: str, rua_range, nivel_range):
    rua = random.choice(rua_range)
    nivel = random.choice(nivel_range)
    posicao = random.randint(1, 10)
    lado = random.choice(["A", "B"])

    return f"{zona}.{rua:02}.{nivel:02}{posicao:02}.{lado}"


def sugerir_endereco(produto):

    if not produto:
        raise ValueError("Produto inválido para slotting")

    if produto.tipo == "termolabil":
        endereco = gerar_endereco("2", range(1, 5), range(1, 3))
        return {
            "endereco": endereco,
            "descricao": "Área refrigerada para produtos termolábeis",
            "criterio": "tipo_termolabil"
        }

    if produto.tipo == "controlado":
        endereco = gerar_endereco("3", range(1, 5), range(1, 3))
        return {
            "endereco": endereco,
            "descricao": "Área restrita para produtos controlados",
            "criterio": "tipo_controlado"
        }

    if produto.giro == "alto":
        endereco = gerar_endereco("1", range(1, 10), range(1, 2))
        return {
            "endereco": endereco,
            "descricao": "Próximo à expedição devido ao alto giro",
            "criterio": "giro_alto"
        }

    if produto.giro == "medio":
        endereco = gerar_endereco("1", range(10, 20), range(1, 3))
        return {
            "endereco": endereco,
            "descricao": "Área intermediária para giro médio",
            "criterio": "giro_medio"
        }

    endereco = gerar_endereco("1", range(20, 30), range(3, 5))
    return {
        "endereco": endereco,
        "descricao": "Área distante devido ao baixo giro",
        "criterio": "giro_baixo"
    }