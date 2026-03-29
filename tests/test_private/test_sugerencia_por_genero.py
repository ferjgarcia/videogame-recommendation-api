"""
Tests que debés implementar: sugerencia con filtro por género.
Completar los tests según el contrato de la API.
"""

import pytest

from conftest import JUEGO_TEST_ID

def test_sugerencia_con_genero_solo_devuelve_ese_genero(client, wikidata_mock):
    r = client.post("/usuarios", json={"nombre": "userSugerido"})
    usuarioId = r.get_json()["id"]
    client.get("/juegos?q=zelda&fuente=wikidata")

    client.post(f"/usuarios/{usuarioId}/juegos", json={
        "juego_id": JUEGO_TEST_ID,
        "tengo": True,
        "quiero": False,
        "jugado": False,
        "me_gusta": False,
    })
    resp = client.get(f"/usuarios/{usuarioId}/sugerencia?genero=Aventura")
    assert resp.status_code == 200
    
    


def test_sugerencia_genero_sin_coincidencias_404(client, wikidata_mock):
    # TODO: Sin juegos del género pedido debe devolver 404
    r = client.post("/usuarios", json={"nombre": "userSugerido"})
    usuarioId = r.get_json()["id"]
    client.get("/juegos?q=zelda&fuente=wikidata")
    client.get("/juegos")

    client.post(f"/usuarios/{usuarioId}/juegos", json={
        "juego_id": JUEGO_TEST_ID,
        "tengo": True,
        "quiero": False,
        "jugado": False,
        "me_gusta": False,
    })
    resp = client.get(f"/usuarios/{usuarioId}/sugerencia?genero=Terror")
    assert resp.status_code == 404
