"""
Tests que debés implementar: casos borde de la lista de juegos.
Contrato: POST con juego_id (id del catálogo). Completar según openapi.yaml.
"""

import pytest


@pytest.fixture
def usuario_id(client):
    r = client.post("/usuarios", json={"nombre": "UsuarioBorde"})
    assert r.status_code == 201
    return r.get_json()["id"]


def test_agregar_juego_falta_campo_obligatorio_400(client, usuario_id):
    # TODO: POST sin un campo obligatorio (ej. juego_id) debe devolver 400
    body_incompleto = {"tengo": True} 
    resp = client.post(f"/usuarios/{usuario_id}/juegos", json=body_incompleto)
    assert resp.status_code == 400
    assert "error" in resp.get_json()


def test_actualizar_juego_id_inexistente_404(client, usuario_id):
    # TODO: PUT /usuarios/<id>/juegos/Q99999 (no en lista) debe devolver 404
    resp = client.put(f"/usuarios/{usuario_id}/juegos/Q_NO_EXISTO", json={"tengo": True})
    assert resp.status_code == 404


def test_eliminar_juego_no_en_lista_404(client, usuario_id):
    # TODO: DELETE /usuarios/<id>/juegos/<juego_id> con juego no en la lista debe devolver 404
    resp = client.delete(f"/usuarios/{usuario_id}/juegos/Q_NO_EXISTO")
    assert resp.status_code == 404


def test_agregar_juego_id_inexistente_404(client, usuario_id):
    # TODO: POST con juego_id que no existe en catálogo ni Wikidata debe devolver 404
    body = {
        "juego_id": "QERROR", 
        "tengo": True, "quiero": False, "jugado": False, "me_gusta": False
    }
    resp = client.post(f"/usuarios/{usuario_id}/juegos", json=body)
    assert resp.status_code == 404


def test_ordenar_por_fecha_lanzamiento(client, usuario_id):
    # TODO: GET juegos con ordenar=fecha_lanzamiento debe devolver ordenado
    client.post(f"/usuarios/{usuario_id}/juegos", json={
        "juego_id": "Q1068093", "tengo": True, "quiero": False, "jugado": False, "me_gusta": False
    })
    # campo existente,orden invalido
    resp = client.get(f"/usuarios/{usuario_id}/juegos?ordenar=nombre&orden=MAGIA")
    assert resp.status_code == 400

def test_ordenar_campo_invalido_400(client, usuario_id):
    #campo que no existe en la lista de permitidos
    endpoint = f"/usuarios/{usuario_id}/juegos?ordenar=ID_QUE_NO_EXISTE"
    resp = client.get(endpoint)
    assert resp.status_code == 400

def test_actualizar_y_eliminar_usuario_inexistente_404(client):
    assert client.put("/usuarios/99999/juegos/Q1", json={}).status_code == 404
    assert client.delete("/usuarios/99999/juegos/Q1").status_code == 404

def test_peticiones_sin_json_400(client, usuario_id):
    # para q falle json
    resp_post = client.post(f"/usuarios/{usuario_id}/juegos", data="no-json")
    resp_put = client.put(f"/usuarios/{usuario_id}/juegos/Q1", data="no-json")
    assert resp_post.status_code == 400
    assert resp_put.status_code == 400