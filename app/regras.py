"""Comportamento inicial da planilha. Edite as duas funções após o aceite."""


def ordenar(pedidos):
    """Entrega os registros abertos, recebidos do banco, na ordem inicial."""
    return sorted(pedidos, key=lambda pedido: pedido["protocolo"])


def validar_resolucao(texto):
    """Devolve a resposta normalizada ou lança ValueError com mensagem legível."""
    return texto.strip()
