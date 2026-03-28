"""
Tests que debés implementar: sugerencia con filtro por género.
Completar los tests según el contrato de la API.
"""

import pytest

from conftest import JUEGO_TEST_ID

def test_sugerencia_con_genero_solo_devuelve_ese_genero(client, wikidata_mock):
    r = client.post("/usuarios", json={"nombre": "userSugerido"})
    usuarioId = r.get_json()["id"]

    # 1. buscar en wikidata → debe poblar catálogo
    r_busqueda = client.get("/juegos?q=zelda&fuente=wikidata")
    print("BUSQUEDA STATUS:", r_busqueda.status_code)
    print("BUSQUEDA RESP:", r_busqueda.get_json())

    # 2. verificar que el catálogo tiene el juego
    r_catalogo = client.get("/juegos")
    print("CATALOGO:", r_catalogo.get_json())

    # 3. agregar a lista
    r_post = client.post(f"/usuarios/{usuarioId}/juegos", json={
        "juego_id": JUEGO_TEST_ID,
        "tengo": True,
        "quiero": False,
        "jugado": False,
        "me_gusta": False,
    })
    print("POST JUEGO STATUS:", r_post.status_code)
    print("POST JUEGO RESP:", r_post.get_json())

    resp = client.get(f"/usuarios/{usuarioId}/sugerencia?genero=Aventura")
    print("SUGERENCIA:", resp.status_code, resp.get_json())
    assert resp.status_code == 200
    
    


def test_sugerencia_genero_sin_coincidencias_404(client):
    # TODO: Sin juegos del género pedido debe devolver 404
    pytest.skip("Implementar test")
