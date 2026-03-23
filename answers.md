# Fase 0: Respuestas

## Ejemplo 1 - Búsqueda de entidades en Wikidata

### Consigna
- ¿Qué valor aparece en la clave `searchinfo.search`?
- En la lista `search`, elegí un resultado que parezca un videojuego: ¿cuál es su `id` (Q-id), `label` y `description`?

### Comando curl
curl -A "LabRedes2026/1.0" "https://www.wikidata.org/w/api.php?action=wbsearchentities&search=zelda&language=es&format=json" | python3 -m json.tool

### Respuestas
- EL valor que aparece en searchinfo.search es `"search": "zelda"`.
- Elegimos el resultado tal que: `"Id": "Q12395"`, `"label":"The Legend of Zelda"` y `"description": "1986 action-adventure video game"`.

## Ejemplo 2 — Obtener una entidad por ID

### Consigna
- Dentro de `entities.<QID>.labels`, ¿qué `value` aparece para el idioma `es` y para `en`?
- Dentro de `entities.<QID>.descriptions`, ¿qué descripción en `es` te devuelve para ese juego?

### Comando curl
curl -A "LabRedes2026/1.0" "https://www.wikidata.org/w/api.php?action=wbgetentities&ids=Q12395&format=json&props=labels|descriptions" | python3 -m json.tool

### Respuestas
- Los resultados para cada uno en labels son:  `"es": "The Legend of Zelda"`, `"en":"The Legend of Zelda"`.
- Los resultados para cada uno en descriptions son: `"es": "videojuego de 1986"` y `"en": "1986 action-adventure video game"`

### Ejemplo 3 — Búsqueda con otro término y límite

### Consigna
- ¿Cuántos elementos hay en la lista `search` cuando usás `limit=5`?
- ¿Encontrás en los resultados algún videojuego de la saga Mario? ¿Cuál es su `id` y su `description`?

### Comando curl
curl -A "LabRedes2026/1.0" "https://www.wikidata.org/w/api.php?action=wbsearchentities&search=mario&language=es&limit=5&format=json" | python3 -m json.tool

### Respuestas
- Cuando usas limit=5, en search podemos encontrar `5 resultados` solamente. Es decir 5 entradas de wikipedia.
- No encuentro una entrada particular de la saga Mario, pero si encuentro la franquicia de videojuegos Mario con: `"id": "Q4803535"` y `"description": "media franchise"`.

### Ejemplo 4 — Ideada por el grupo

### Consigna
- Usando el primer comando curl, ¿Cuál es la `description` del primer resultado?¿Y su `id`? 
- Si añadimos el parámetro `continue=2` (Segundo comando), ¿Aparece el mismo primer resultado?¿Por qué se da esto?

### Comando curl
curl -A "LabRedes2026/1.0" "https://www.wikidata.org/w/api.php?action=wbsearchentities&search=Argentina&language=es&limit=3&format=json" | python3 -m json.tool

curl -A "LabRedes2026/1.0" "https://www.wikidata.org/w/api.php?action=wbsearchentities&search=Argentina&language=es&limit=3&format=json&continue=2" | python3 -m json.tool

### Respuestas
- Si buscamos el Argentina, encontramos que: `"description": "country in South America"` y `"id": "Q414"`. Es decir, el primer resultado es aquel que se refiere al país en si.
- En cambio, ahora no aparece el país en primer lugar, aparece Argentina como nombre femenino. Esto se da debido a que el parámetro `continue=2` ejecuta un offset en la búsqueda, por lo tanto se salteará los primeros 2 resultados que nos aparezcan. 


# Parte 3: Comandos y Demostración

## Preparación
Primero activamos el entorno virtual de docker junto a la vm usando las instrucciones de la parte 2.

## Comandos
Una vez listo el entorno, hacemos make docker-run en una terminal, y en otra ejectuamos los siguientes comandos.

# GET - Listar usuarios
```bash
curl -X 'GET'   'http://localhost:5000/usuarios'   -H 'accept: application/json'
```
Nos tendría que dar ``[]`` como resultado.

# POST - Crear usuarios
```bash
 curl -X 'POST' \
  'http://localhost:5000/usuarios' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "nombre": "Julian"
}'
```
Nos tendría que dar ``{"id":1,"nombre":"Julian"}``

# GET - Obtener usuario
```bash
curl -X 'GET' \
  'http://localhost:5000/usuarios/1' \
  -H 'accept: application/json'
```
Nos tendría que dar ``{"id":1,"nombre":"Julian"}`` como resultado.

# PUT - Actualizar usuario
```bash
curl -X 'PUT' \
  'http://localhost:5000/usuarios/1' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "nombre": "Roberto"
}'
```
Nos tendría que dar ``{"id":1,"nombre":"Roberto"}``como resultado.

# DELETE - Eliminar usuario
```bash
curl -X 'DELETE' \
  'http://localhost:5000/usuarios/1' \
  -H 'accept: application/json'
```
Nos tendría que dar ``{"mensaje":"Usuario eliminado"}`` como resultado.