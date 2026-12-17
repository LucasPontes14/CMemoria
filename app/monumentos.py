import unicodedata

MONUMENTOS = [
    {"slug": "santuario", "nome": "Santuário Nossa Senhora da Conceição", "endpoint": "santuario", "pin": "p1"},
    {"slug": "verde-nasce", "nome": "Engenho Verde-Nasce", "endpoint": "verde_nasce", "pin": "p2"},
    {"slug": "solar-antunes", "nome": "Solar Antunes", "endpoint": "solar_antunes", "pin": "p3"},
    {"slug": "usina", "nome": "Usina São Francisco", "endpoint": "sao_francisco", "pin": "p4"},
    {"slug": "mercado-publico", "nome": "Mercado Público", "endpoint": "mercado_publico", "pin": "p5"},
    {"slug": "biblioteca-municipal", "nome": "Biblioteca Municipal", "endpoint": "biblioteca_municipal", "pin": "p6"},
    {"slug": "museu-nilo-pereira", "nome": "Museu Nilo Pereira", "endpoint": "museu_nilo_pereira", "pin": "p7"},
    {"slug": "estacao-ferroviaria", "nome": "Estação Ferroviária", "endpoint": "estacao_ferroviaria", "pin": "p8"},
]

MONUMENTOS_POR_SLUG = {m["slug"]: m for m in MONUMENTOS}


def _normalizar(texto):
    sem_acento = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode("ascii")
    return sem_acento.casefold().strip()


def buscar(termo):
    palavras = _normalizar(termo or "").split()
    if not palavras:
        return []
    return [m for m in MONUMENTOS if all(p in _normalizar(m["nome"]) for p in palavras)]
