# Recomendador de Videojuegos — Laboratorio 1 (2026)

Proyecto base para implementar la API según el contrato en `openapi.yaml`. El archivo **openapi.yaml** define los endpoints; las rutas están registradas en **app.py** y la lógica de cada una se implementa en los módulos de **src/** (usuarios, juegos, sugerencias, wikidata, filtros).

## Requisitos

- **Docker (recomendado)** para ejecutar la API y el grading sin instalar Python localmente.
- Alternativa: Python 3.10 o superior, venv y `pip install -r requirements.txt`.

## Descripción de módulos principales

### src
Directorio principal en el cual se guardan los archivos con la funcionalidad del código.
1. **app-py:** Punto de entrada de la API. Crea la app Flask, registra todas las rutas y sirve openapi.yaml y la documentación Swagger en /docs.
2. **auth_common.py:** Módulo de ayuda para la autentificación del usuario (registro, login y tokens).
3. **auth.py:** Funciones principales y seguras para la autentificación de los usuarios.
4. **filtros.py:** Funciones de filtrado para juegos.py y wikidata.py.
5. **juegos.py:** Endpoints de la lista de juegos de cada usuario.
6. **store.py:** Almacén con persistencia SQLite para usuarios, catálogo de juegos y listas por usuario.
7. **sugerencias.py:** Implementación endpoint para sugerir un juego aleatorio al usuario.
8. **usuarios.py:** Todos los endpoints relacionados a usuarios.
9. **wikidata.py:** Integración con la API de Wikidata para buscar y obtener videojuegos.

### tests
Directorio en el cual se guarda todos los test de naturaleza pública o privada. Los públicos fueron dados por la cátedra previamente y deben pasar para cumplir el contrato, mientras que los privados fueron implementados por el grupo y cubren casos borde y funcionalidades adicionales.

Ejecución:
make test — Ejecuta todos los tests con pytest.
make grade — Ejecuta grading completo (tests, cobertura >=70%, lint con Ruff, complejidad ciclomática <=8).
Cobertura y calidad: Los tests en test_metrics.py verifican automáticamente estilo y complejidad.

### answers.md
Archivo markdown con las respuestas a la entrega parcial. 

## Metodología de trabajo

Seguimos bastante de cerca el orden sugerido de trabajo. 
1. Entrega parcial completa.
2. Lista de juegos por usuario y filtro junto a su test.
3. Sugerencias de juegos junto a su test privado.
4. Wikidata completo.

Cada integrante fue subiendo su parte al repositorio a medida que lo iba resolviendo, siendo revisado luego por los demás. Se debatió mucho en el chat interno del grupo acerca de varias decisiones de diseño, así como ayudándose mutuamente. 
Fuera de esas 4 grandes partes del trabajo, las demás partes (más pequeñas en naturaleza) fueron hechas un poco por todos.

## Endpoints

## Endpoints de la API

La API cumple con el contrato definido en `openapi.yaml`. Estos son los endpoints principales:

| Método | Ruta | Descripción |
|--------|------|-------------|
| GET | `/health` | Health check para monitoreo. |
| GET | `/usuarios` | Lista todos los usuarios. |
| POST | `/usuarios` | Crea un nuevo usuario (body: `nombre`, `password`). |
| GET | `/usuarios/<id>` | Obtiene detalles de un usuario. |
| PUT | `/usuarios/<id>` | Actualiza un usuario. |
| DELETE | `/usuarios/<id>` | Elimina un usuario. |
| GET | `/usuarios/<id>/juegos` | Lista juegos del usuario (filtros: `genero`, `ordenar`, `orden`). |
| POST | `/usuarios/<id>/juegos` | Agrega un juego a la lista del usuario (body: `juego_id`, etc.). |
| PUT | `/usuarios/<id>/juegos/<juego_id>` | Actualiza un ítem en la lista (tengo, quiero, etc.). |
| DELETE | `/usuarios/<id>/juegos/<juego_id>` | Elimina un juego de la lista. |
| GET | `/usuarios/<id>/sugerencia` | Sugiere un juego aleatorio (opcional: `genero`). |
| GET | `/juegos` | Lista el catálogo de juegos (búsqueda: `q`, `fuente=wikidata`, filtros). |
| GET | `/juegos/<id>` | Obtiene detalles de un juego. |

Para documentación interactiva, visita `http://localhost:5000/docs` con la API corriendo.

## ENLACE AL VIDEO:

## Configuración y uso

### Con Docker (recomendado)

```bash
make docker-build
make docker-run
```

Con la API corriendo, abrí **http://localhost:5000/docs**. Para verificar tests, cobertura, lint y complejidad sin tener Python local:

```bash
make docker-grade
```

Necesitás un archivo `.env` en la raíz (copiá desde `.env.example`). Los datos se persisten en SQLite (por defecto `instance/datos.db`). Para volver a empezar con datos vacíos: `make clean-db`.

### Alternativa con venv

```bash
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env        # Opcional: WIKIDATA_USER_AGENT para llamadas a Wikidata
make run
```
Si no usás make: `PYTHONPATH=. python3 -m src.app`.

- `make test` — Ejecuta los tests
- `make grade` — Ejecuta el script de grading (tests + cobertura + lint + complejidad)
- `make lint` — Ruff y radon
- `make clean-db` — Borra la base SQLite para empezar de cero con datos vacíos

Los tests en **test_metrics.py** comprueban estilo (ruff) y complejidad ciclomática; si fallan, corregir el código en **src/** (refactorizar funciones demasiado largas o con muchas ramas).

## Glosario

- **API:** Aplication Program Interface. Es una interfaz que permite que dos programas se comuniquen entre sí.
- **API REST**: Representational State Transfer. Estilo arquitectónico para contstruir APIs basado en http.
- **Endpoint:** URL (ruta) que expone una operación de la API; típicamente un método HTTP sobre un path (ej. `GET /usuarios`).
- **Recurso:** Entidad identificada por una URL (p. ej. un usuario, una lista de juegos). En REST, las operaciones se aplican sobre recursos.
- **Idempotencia:** Una operación es idempotente si ejecutarla varias veces produce el mismo resultado que una vez (ej. `GET` no cambia estado; `PUT` de un mismo cuerpo suele ser idempotente).
- **Contrato de API:** Especificación (aquí, OpenAPI) que define métodos, rutas, cuerpos y respuestas esperadas.
- **Cobertura de tests:** Refiere a que porcentaje de los tests cubre el código.
- **Complejidad ciclomática:** En cuántas formas mi código puede ramificarse y complejizarse.
- **Linters:** Es un formateador que se asegura que tu código siga ciertas convenciones de escritura. En nuestro caso es RUFF.
- **Docker:** Programa el cual nos permite correr, guardar, modificar sobre contenedores(especie de máquinas virtuales de menor costo).
- **Health Check:** Verificación del estado de la aplicación.
- **Timeout:** Tiempo que se suele dar límite en el cual si el cliente o servidor no responde, se cierra la conexión automáticamente.
- **Variables de entorno:** Variable que se declara por fuera del programa, generalmente en el entorno en el que el mismo corre.
- **Proxy (en este lab):** Nuestra API actúa como cliente frente a Wikidata y como servidor frente al usuario; ante fallos de la API externa devolvemos 502 (Bad Gateway).
- **Framework:** Conjunto de herramientas y estructuras predefinidas para desarrollar apps web.
- **Flask:** Versión minimalista y más veloz de un framework de Python.
- **Hash:** Función unidireccional que convierte la contraseña en un string irreversible.
- **Token:** Credencial digital segura emitida por el servidor que verifica al usuario sin necesidad de usar la contraseña siempre.
- **TTL:** Token con expiración. Token el cual pasado cierto tiempo, el servidor rechaza.

## Autentificación básica

Al registrarse, se crea el usuario y la contraseña. La contraseña es guardada como un hash en la base de datos.
Al iniciar sesión, lo que envía el usuario como contraseña es hasheado (pasado por la función hash) y comparado SIN DESCIFRAR con lo guardado en la base de datos. Al mismo tiempo se crea un token opaco con expiración para el usuario el cual el servidor luego deberá validar.

Usamos la librería Werkzeug para el hasheo de contraseñas, donde usamos la sección security con la función check_password_hash.

Un ejemplo de la funcionalidad es:

```curl -X 'POST' \
  'http://localhost:5000/auth/registro' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "username": "El_Pepe_Argento",
  "nombre": "Pepe",
  "password": "Casado_con_hijos"
}' 
```
Esto creará un usuario nuevo llamada Pepe.

```curl -X 'POST' \
  'http://localhost:5000/auth/login' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "username": "El_Pepe_Argento",
  "password": "Casado_con_hijos"
}'
```
Esto iniciará sesión en la cuenta de dicho usuario y nos dará su token correspondiente el cual será usado para acceder a endpoints protegidos como la gestión de una lista de juegos. Si este expiró o es inválido, no se dejará realizar la operación.

## Uso de IA

En este proyecto se buscó usar la IA como una herramienta, no un reemplazo. Algunos asistentes usados fueron Claude, ChatGPT, Copilot y Gemini dependiendo el integrante. 

Las partes donde más fueron usados fue en ayudarnos a entender que estábamos haciendo mal. Nuestra metodología era: Leer el enunciado, averiguar documentación de ayuda para implementarlo, leer el enunciado de nuevo, implementar las funciones solos, correr tests, interpretar los resultados e intentar corregir errores. En caso que no entendiésemos que estábamos haciendo o donde estaba el error, pedíamos ayuda a la IA para que nos "de un empujoncito en la dirección correcta", no se lo usó para escribir funciones de cero.

También sirvió en caso de no tener que leer una documentación completa. Si la misma era muy extensa o sentíamos que estábamos leyendo mucho pero entendiendo poco, le pedíamos ayuda a la IA para que nos reformule y ayude a entender mejor. Otra funcionalidad era para hacer auditoría de código, en caso que sintamos que hicimos un código funcional pero ineficiente, le pedíamos ayuda para mejorarlo.

Finalmente, el uso fue sobretodo al principio para entender, a medida que fuimos familiarizándonos con el entorno y aprendiendo más acerca de los temas relacionados al laboratorio, el uso de la misma se fue reduciendo cada ves más. 

## Preguntas conceptuales y reflexión
#### ¿Qué es una API REST?
Es un tipo especifico de API que sigue un estilo arquitectonico REST, la cual es una interfaz para conectar varios sitemas basados en el protocolo HTTP. Nos permite obtener (`GET`), modificar (`PUT`), generar(`POST`) y eliminar (`DELETE`) datos principalmente en formatos JSON o XML por ejemplo. 

#### ¿Qué es un contrato de API?
Es el acuerdo formal que define como se debe usar una API, que podes pedirle, como pedirlo y que te va a responder. El contrato de API se definen principalmente el uso de endpoints, ya sea con `get`, `put`, etc; codigos de estado, formato de respuesta y parametros esperados. 

### ¿Para qué sirven los tests y la covertura?
Los tests sirven para corroborar que el funcionamiento de los modulos implementados sea el esperado, permitiendo simular ("mockear") el comportamiento de una dependencia real. para testear de forma aislada sin depender de una base de datos por ejemplo.
La covertura sirve para saber que porcentaje del código es ejecutado por los tests, se recomienda tener una covertura alta, pero que sea alta no significa que este bien.

### ¿Qué es la complejidad ciclomática? ¿Por qué se limita?
Es una metrica que mide cuantos caminos independientes puede tomar la ejecución de un código, basandose en los ciclos, ifs, etc.
Principalmente se limita para no complejizar el código y perder teimpo realizando todos los casos para tests, en general cuando se supera el limite es una clara señal para refactorizar el código.

### ¿Qué es un linter?
Es una herramienta que revisa el código estrictamente sin ejecutarlo, dando un aviso si encuentra problemas.

### ¿Para qué sirve docker?
En este proyecto docker nos facilita la instalacion de las dependencias en cualquier máquina, ya que con un simple comando nos permite "setear" todo lo necesario para que poder ejecutarlo.

### ¿Cómo realizamos el debbugging?
Como principal debugging usamos los `print` junto con el comando `pytest -s` para poder ver los valores que tomaban las variables en tiempo real a la hora de ejecutar el código, un método simple y eficaz que nos permitió corregir varios errores.

## Problemas encontrados
Al ejecutar los tests nos encontramos que tenia errores de que se intentaba escribir en la base de datos de solo lectura, pero ejecutando el siguiente comando:
    ` ls -la instance/datos.db `
el archivo de la base de datos si tiene permisos de lectura y escritura, por ende revisando los archivos dentro del directorio *tests*, vimos que en el arhivo `store.py` inicializa la DB en tiempo de import, lo que hace imposible configurarla desde los fixtures por eso al hacer 
```
    os.path.abspath(":memory:")
```
dentro de `confest.py` me devolvia una ruta inexistente, por ende no tiene permisos, una solucion rapida fue pasarle una ruta absoluta temporal en la cual le permite usar esa base de datos para los tests.

## Decisiones de Diseño y Arquitectura

Algunas decisiones de diseño que tomamos fue el seguir una sintaxis y formateo de código similares a las funciones proveidas por la cátedra, por ejemplo manteniendo el uso de mensajes de HTTP tales como 200 (success).

 Decidimos tener un manejo de errores robusto, devolviendo None en caso de fallos para evitar interrupciones bruscas a la app además de usar funciones try y catch. Otra fue el uso de la función random.choice para aleatorizar la sugerencia de juegos. Finalmente, una decisión muy importante fue el uso constante de funciones y estructuras lazy, adaptado en cada módulo a sus diferentes necesidades.

Decidimos implementar una capa de persistencia completa usando SQLite para almacenar todos los datos correspondiente, ya que quisimos que la información se mantuviese aunque reiniciemos la app. Optamos por un almacén centralizado con estructuras de datos en memoria que se sincronizan con la base de datos mediante funciones de persistencia lazy.

Para la integración con Wikidata usamos una carga lazy para obtener juegos solo cuando se necesitan. Tmbién un pipeline de mapeo de datos con funciones helper para buscar, filtrar y mapear entidades e intentamos minimizar las solicitudes a la API externa.

En gestión de listas de juegos, usamos operaciones CRUD atómicas que validan todas las precondiciones antes de modificar datos, para asegurar consistencia y evitar datos erróneos o incompletos. Usamos timestamps automáticos para rastrear cuándo se agregan juegos y prevenimos los duplicados(idempotencia).

El filtrado y ordenamiento lo diseñamos con responsabilidad única, reutilizable en múltiples partes del código, con mapeo flexible de campos para adaptarse a diferentes estructuras de datos, y operaciones no mutantes que crean nuevas listas en lugar de modificar las originales, para facilitar el debugging y evitar efectos secundarios.

Para las sugerencias de juegos, decidimos una arquitectura modular con funciones helper en capas: Primero obtener candidatos, después filtrar por género opcional, y finalmente seleccionar aleatoriamente, devolviendo siempre detalles completos del juego para una mejor experiencia de usuario.

En autenticación y seguridad, elegimos hashing de contraseñas con Werkzeug para protección fuerte, y gestión de tokens basada en UUID con expiración configurable, persistidos en la base de datos para evitar pérdida al reiniciar, además de separar credenciales en una tabla dedicada y forzar unicidad de nombres de usuario para mayor seguridad.