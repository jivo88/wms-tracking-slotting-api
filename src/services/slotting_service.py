import random

def gerar_endereco(zona, rua_range, nivel_range):
    rua = random.choice(rua_range)
    nivel = random.choice(nivel_range)
    posicao = random.randint(1, 10)
    lado = random.choice(["A", "B"])

    return f"{zona}.{rua:02}.{nivel:02}{posicao:02}.{lado}"


def sugerir_endereco(produto):
    #  Termolábil
    if produto.tipo == "termolabil":
        endereco = gerar_endereco("2", range(1, 5), range(1, 3))
        return {
            "endereco": endereco,
            "descricao": "Área refrigerada para produtos termolábeis"
        }

    #  Controlado
    if produto.tipo == "controlado":
        endereco = gerar_endereco("3", range(1, 5), range(1, 3))
        return {
            "endereco": endereco,
            "descricao": "Área restrita para produtos controlados"
        }

    #  Alto giro
    if produto.giro == "alto":
        endereco = gerar_endereco("1", range(1, 10), range(1, 2))
        return {
            "endereco": endereco,
            "descricao": "Rua próxima à expedição devido ao alto giro de caixas padrões"
        }

    #  Médio giro
    if produto.giro == "medio":
        endereco = gerar_endereco("1", range(10, 20), range(1, 3))
        return {
            "endereco": endereco,
            "descricao": "Área intermediária para giro médio ou saída normal de flow"
        }

    #  Baixo giro
    endereco = gerar_endereco("1", range(20, 30), range(3, 5))
    return {
        "endereco": endereco,
        "descricao": "Área distante devido ao baixo giro"
    }