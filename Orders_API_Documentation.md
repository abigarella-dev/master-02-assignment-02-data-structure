# Desarrollo de una API REST para la gestión de productos y pedidos con estructuras de datos avanzadas

**Autora:** Alba Bigarella Martínez  
**Curso académico:** 2026-2027  
**Formación:** Máster en Desarrollo de Aplicaciones Web

---

## Índice

1. [Introducción](#1-introducción)
2. [Objetivos](#2-objetivos)
3. [Análisis del proyecto](#3-análisis-del-proyecto)
    3.1. [Estructura del proyecto](#31-estructura-del-proyecto)
    3.2. [Flujo del proyecto](#32-flujo-del-proyecto)
4. [Desarrollo del proyecto](#4-desarrollo-del-proyecto)
    4.1. [Preparación del entorno de trabajo](#41-preparación-del-entorno-de-trabajo)
    4.2. [Estructuras de datos](#42-estructuras-de-datos)
    4.3. [Serialización y deserialización con JSON](#43-serialización-y-deserialización-con-json)
    4.4. [Modelos y validación de datos](#44-modelos-y-validación-de-datos)
    4.5. [Servicios y reglas de negocio](#45-servicios-y-reglas-de-negocio)
    4.6. [Endpoints de la API](#46-endpoints-de-la-api)
5. [Pruebas](#5-pruebas)
    5.1. [Pruebas de las estructuras y los servicios](#51-pruebas-de-las-estructuras-y-los-servicios)
    5.2. [Gestión de productos](#52-gestión-de-productos)
    5.3. [Gestión de pedidos](#53-gestión-de-pedidos)
    5.4. [Actualización y eliminación de pedidos](#54-actualización-y-eliminación-de-pedidos)
    5.5. [Comprobación de la persistencia en JSON](#55-comprobación-de-la-persistencia-en-json)
6. [Observaciones](#6-observaciones)
7. [Conclusiones](#7-conclusiones)
8. [Bibliografía y recursos utilizados](#8-bibliografía-y-recursos-utilizados)

---

# 1. Introducción

El objetivo de este proyecto es desarrollar una API REST con Python y FastAPI que permita gestionar los productos y los pedidos de una tienda en línea.

La aplicación permite crear productos y consultarlos por su id, así como crear, consultar, listar, actualizar y eliminar pedidos. Cada pedido está formado por varios productos, y cada uno de ellos tiene su propia cantidad.

Los datos se almacenan en memoria mediante estructuras de datos implementadas desde cero: un **árbol binario de búsqueda (BST)** para los productos y una **lista enlazada** para los pedidos. Para que la información no se pierda al apagar el servidor, se utiliza **JSON** para serializar los datos en archivos y deserializarlos al arrancar.

El desarrollo se ha organizado en módulos, separando las estructuras de datos, la validación, la lógica y los endpoints. Por último, se han realizado pruebas con scripts de Python y con Bruno, comprobando el funcionamiento en diferentes situaciones de error.

# 2. Objetivos

El objetivo principal es desarrollar una API REST funcional para gestionar productos y pedidos, utilizando estructuras de datos avanzadas y serialización JSON.

Los objetivos específicos son:

- Implementar un árbol binario de búsqueda para almacenar los productos y permitir búsquedas eficientes por id
- Implementar una lista enlazada para almacenar los pedidos donde cada nodo representa un pedido con varios productos
- Crear una API REST con FastAPI que incluya los siguientes endpoints: crear producto, consultar producto por ID, crear pedido, consultar pedido por ID, actualizar pedido, eliminar pedido y listar todos los pedidos
- Utilizar JSON para serializar y deserializar los datos de productos y pedidos
- Validar los datos recibidos mediante Pydantic y gestionar los errores con códigos HTTP
- Gestionar el stock de los productos al crear, modificar, cancelar y eliminar pedidos
- Probar los endpoints y documentar el desarrollo y los resultados obtenidos

# 3. Análisis del proyecto

Antes de empezar la implementación se definió una arquitectura modular, decidiendo desarrollar el proyecto **de dentro hacia fuera**: primero las estructuras de datos, después la serialización, los modelos, los servicios y, por último, los routers. 

## Repositorio de GitHub

El código fuente del proyecto se encuentra disponible en el siguiente repositorio de GitHub:

**[Orders API – GitHub Repository](https://github.com/abigarella-dev/master-02-assignment-02-data-structure)**

## 3.1. Estructura del proyecto

```text
master-02-assignment-02-data-structure/
│
├── main.py
│
├── configuration/
│   ├── __init__.py
│   └── config.py
│
├── data_structures/
│   ├── __init__.py
│   ├── bst.py
│   └── linked_list.py
│
├── models/
│   ├── __init__.py
│   ├── products.py
│   └── orders.py
│
├── routers/
│   ├── __init__.py
│   ├── products.py
│   └── orders.py
│
├── services/
│   ├── __init__.py
│   ├── errors.py
│   ├── storage.py
│   ├── product_service.py
│   └── order_service.py
│
├── data/
│   ├── products.json
│   └── orders.json
│
├── tests/
│   ├── __init__.py
│   ├── test_bst.py
│   ├── test_linked_list.py
│   ├── test_storage.py
│   ├── test_models.py
│   └── test_services.py
│
├── .env
├── .env.template
├── .gitignore
├── requirements.txt
├── images/
├── Orders_API_Documentation.md
└── README.md
```

La organización de los archivos responde a las siguientes responsabilidades:

| Archivo / Carpeta | Descripción |
|---|---|
| `main.py` | Crea la instancia de FastAPI y registra los routers. |
| `configuration/config.py` | Lee las variables del archivo `.env` y define las rutas de los archivos JSON. |
| `data_structures/bst.py` | Implementa el árbol binario de búsqueda (`BSTNode` y `BinarySearchTree`) usado para los productos. |
| `data_structures/linked_list.py` | Implementa la lista enlazada (`ListNode` y `LinkedList`) usada para los pedidos. |
| `models/products.py` | Modelos Pydantic de los productos. |
| `models/orders.py` | Modelos Pydantic de los pedidos y de sus líneas. |
| `services/errors.py` | Excepciones propias (`NotFoundError` y `ConflictError`) que los routers traducen a códigos HTTP. |
| `services/storage.py` | Serialización y deserialización de las estructuras a archivos JSON. |
| `services/product_service.py` | Lógica de negocio de los productos y gestión del stock sobre el BST. |
| `services/order_service.py` | Lógica de negocio de los pedidos sobre la lista enlazada. |
| `routers/products.py` | Endpoints de productos. |
| `routers/orders.py` | Endpoints de pedidos. |
| `data/` | Archivos JSON donde se guardan los productos y los pedidos. |
| `tests/` | Scripts de comprobación de las estructuras, el almacenamiento, los modelos y los servicios. |
| `.env`, `.env.template`, `.gitignore`, `requirements.txt` | Configuración local, plantilla de configuración, archivos ignorados por Git y dependencias. |

## 3.2. Flujo del proyecto

Cuando un cliente realiza una petición HTTP, el router la recibe, FastAPI valida los datos con los modelos y el router llama al servicio. El servicio aplica ls lógica establecida, trabaja con el BST o la lista enlazada y guarda los cambios en JSON.

```text
main.py
  ├── routers/products.py
  │     ├── models/products.py
  │     └── services/product_service.py
  │           ├── data_structures/bst.py
  │           └── services/storage.py ── configuration/config.py ── .env
  └── routers/orders.py
        ├── models/orders.py
        └── services/order_service.py
              ├── services/product_service.py  (validación de productos y stock)
              ├── data_structures/linked_list.py
              └── services/storage.py
```

# 4. Desarrollo del proyecto

## 4.1. Preparación del entorno de trabajo

### Creación del entorno virtual

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install fastapi uvicorn python-dotenv
python -m pip freeze > requirements.txt
```

Durante el desarrollo, el comando `uvicorn` ejecutaba una instalación global de Python en lugar de la del entorno virtual, lo que provocaba un error de módulo no encontrado. 

### Organización del proyecto con Git

Se ha utilizado Git con un flujo sencillo: una rama de trabajo `feature/data-structure` creada a partir de `main` que se fusiona al finalizar.

```bash
git clone https://github.com/usuario/master-02-assignment-02-data-structure.git
git switch -c feature/data-structure
```

### Variables de entorno

El archivo `.env` define dónde se guardan los JSON, y `.env.template` muestra las variables necesarias. El archivo `.env` está incluido en `.gitignore`.

```env
DATA_DIR=data
PRODUCTS_FILE=products.json
ORDERS_FILE=orders.json
```

## 4.2. Estructuras de datos

### 4.2.1. Árbol binario de búsqueda BST para productos

En `data_structures/bst.py` se han implementado dos clases:

- `BSTNode`: guarda la clave (`key`, el ID del producto), el valor (`value`, el producto) y los enlaces `left` y `right`.
- `BinarySearchTree`: guarda la raíz (`root`) y el número de nodos (`size`).

| Método | Descripción | Coste medio |
|---|---|---|
| `insert(key, value)` | Baja comparando claves hasta encontrar un hueco. Devuelve `False` si el ID ya existe. | O(log n) |
| `search(key)` | Baja comparando claves. Devuelve el valor o `None`. | O(log n) |
| `in_order()` | Recorre el árbol (izquierda, nodo, derecha) con una pila y devuelve los valores ordenados por ID. | O(n) |
| `delete(key)` | Elimina un nodo contemplando tres casos: sin hijos, un hijo o dos hijos. | O(log n) |

### 4.2.2. Lista enlazada para pedidos

En `data_structures/linked_list.py` se han implementado `ListNode` (con `key`, `value` y `next`) y `LinkedList`:

| Método | Descripción | Coste |
|---|---|---|
| `append(key, value)` | Añade un nodo al final. Devuelve `False` si el ID ya existe. | O(n) por la comprobación de duplicados |
| `find(key)` | Busca un nodo por ID. | O(n) |
| `update(key, new_value)` | Sustituye el valor de un nodo. | O(n) |
| `remove(key)` | Elimina un nodo, actualizando `head` y `tail` si es necesario. | O(n) |
| `traverse()` | Devuelve todos los valores en orden de inserción. | O(n) |

Un detalle importante de `remove` es que si se elimina el último nodo, `tail` debe retroceder al nodo anterior. De lo contrario apuntaría a un nodo eliminado y el siguiente `append` rompería la lista.

## 4.3. Serialización y deserialización con JSON

Todo el código relacionado con archivos se ha concentrado en `services/storage.py`. 

El valor de cada nodo es un diccionario, de modo que `tree.in_order()` y `orders.traverse()` ya devuelven listas que `json` puede convertir directamente a texto.

```text
Al arrancar:      products.json → load_products → BST en memoria
En cada cambio:   BST en memoria → save_products → products.json
```

Las funciones principales son:

- `save_products` y `save_orders`: serializan la estructura a su archivo JSON.
- `load_products` y `load_orders`: leen el archivo y reconstruyen la estructura insertando cada elemento con `insert` o `append`.
- `_read_json`: devuelve una lista vacía si el archivo no existe o está vacío. Si el JSON está mal formado, el error se propaga a propósito para no sobrescribir datos.
- `_write_json`: escribe primero en un archivo temporal y después lo renombra sobre el original (escritura atómica), de modo que una interrupción nunca deja un archivo a medias. Usa `indent=2` para que sea legible y `ensure_ascii=False` para conservar tildes y eñas.

## 4.4. Modelos y validación de datos

**Productos (`models/products.py`)**

| Modelo | Campos y restricciones |
|---|---|
| `ProductCreate` | `name` (1 a 100 caracteres, se eliminan los espacios sobrantes), `price` (mayor que 0) y `stock` (mayor o igual que 0). No incluye `id`, porque lo genera el servidor. |
| `ProductResponse` | `id`, `name`, `price` y `stock`. |

**Pedidos (`models/orders.py`)**

| Modelo | Campos y restricciones |
|---|---|
| `OrderItem` | Una línea del pedido: `product_id` y `quantity`, ambos mayores que 0. |
| `OrderCreate` | Lista `items` con al menos una línea y sin productos repetidos. |
| `OrderUpdate` | `items` y `status` opcionales, lo que permite actualizaciones parciales con `PATCH`. |
| `OrderResponse` | `id`, `status`, `items` (con nombre, precio unitario y subtotal de cada producto) y `total`. |

El campo `status` utiliza `Literal["pending", "shipped", "delivered", "cancelled"]` de modo que cualquier otro valor se rechaza automáticamente con un `422`.

## 4.5. Servicios y reglas de negocio

### Productos `product_service.py`

Las funciones desarrolladas son:

- `create_product`: asigna el siguiente ID (el mayor existente más uno), inserta el producto en el BST y guarda el JSON.
- `get_product`: busca en el BST y lanza `NotFoundError` si no existe.
- `change_stock`: aplica cambios de stock a varios productos a la vez. Primero comprueba todos los cambios y solo después los aplica, de modo que si un producto falla no queda ningún descuento a medias.

### Pedidos `order_service.py`

**Gestión del stock**

| Acción | Efecto en el stock |
|---|---|
| Crear pedido | Se descuenta la cantidad de cada producto. Si un producto no existe (`404`) o falta stock (`409`), no se modifica nada. |
| Editar los `items` | Se aplica solo la diferencia entre las cantidades anteriores y las nuevas. |
| Cancelar pedido | Se devuelve todo el stock. |
| Eliminar pedido no cancelado | Se devuelve todo el stock. |
| Eliminar pedido cancelado | No se toca, ya que se devolvió al cancelar. |

**Estados del pedido**

Todo pedido nace en `pending`. Los cambios de estado siguen un flujo controlado:

```text
pending ──→ shipped ──→ delivered
   │          │
   └── cancelled 
```

`delivered` y `cancelled` son estados finales por lo que un pedido nunca se reactiva y nunca hay que volver a descontar stock. Además, los `items` solo se pueden editar mientras el pedido está en `pending` y no se permite editar los `items` y cancelar en la misma petición.

## 4.6. Endpoints de la API

El archivo `main.py` crea la aplicación y registra los dos routers. Los routers reciben la petición, llaman al servicio y traducen sus excepciones a códigos HTTP.

![Código main.py](images/main.png)

| Método | Endpoint | Descripción | Éxito |
|---|---|---|---|
| `POST` | `/products` | Crear un producto | `201` |
| `GET` | `/products/{product_id}` | Consultar un producto por ID | `200` |
| `POST` | `/orders` | Crear un pedido | `201` |
| `GET` | `/orders` | Listar todos los pedidos | `200` |
| `GET` | `/orders/{order_id}` | Consultar un pedido por ID | `200` |
| `PATCH` | `/orders/{order_id}` | Actualizar los `items` y/o el `status` | `200` |
| `DELETE` | `/orders/{order_id}` | Eliminar un pedido | `204` |

Códigos de error utilizados:

| Código HTTP | Descripción |
|---|---|
| `400 Bad Request` | La petición `PATCH` no contiene ningún campo para actualizar. |
| `404 Not Found` | El producto o el pedido solicitado no existe. |
| `409 Conflict` | No hay stock suficiente o el cambio de estado no está permitido. |
| `422 Unprocessable Entity` | Los datos no cumplen las validaciones de Pydantic. |

La documentación interactiva generada por FastAPI en `/docs` muestra los siete endpoints solicitados.

![Documentación interactiva en /docs](images/docs.png)

# 5. Pruebas

## 5.1. Pruebas de las estructuras y los servicios

Cada pieza se probó de forma aislada al terminarla, mediante scripts en la carpeta `tests/` que usan `assert` y se ejecutan desde la raíz del proyecto:

```bash
python -m tests.test_bst
python -m tests.test_linked_list
python -m tests.test_storage
python -m tests.test_models
python -m tests.test_services
```

## 5.2. Gestión de productos

### 5.2.1. Crear producto

Se realiza una petición `POST /products` con el nombre, el precio y el stock. La API devuelve el producto con su ID generado y un código `201`.

![Crear producto](images/crear-producto.png)

Si se envían datos que no cumplen las validaciones, por ejemplo un precio negativo o un nombre formado solo por espacios, Pydantic rechaza la petición con un `422`.

![Crear producto con precio negativo](images/producto-invalido-precio.png)

![Crear producto con nombre vacío](images/producto-invalido-nombre.png)

### 5.2.2. Consultar producto

Se realiza una petición `GET /products/{product_id}`, que busca el producto en el BST.

![Consultar producto por id](images/listar-producto-id.png)

Si el identificador no existe, la API devuelve un `404`. Si no es un número, la validación devuelve un `422`.

![Producto no encontrado](images/producto-notfound.png)

## 5.3. Gestión de pedidos

### 5.3.1. Crear pedido

Se realiza una petición `POST /orders` con varias líneas de producto. La API devuelve el pedido en estado `pending`, con los datos de cada producto, los subtotales y el total.

![Crear pedido](images/crear-pedido.png)

Se comprueba que el stock del producto se ha descontado.

![Stock descontado tras crear el pedido](images/stock-actualizado-pedido.png)

Se probaron además los casos de error: stock insuficiente (`409`), producto inexistente (`404`) y producto repetido en el mismo pedido (`422`).

![Pedido con stock insuficiente](images/pedido-invalido-cantidad.png)

![Pedido con producto inexistente](images/pedido-invalido.png)

![Pedido con producto repetido](images/pedido-repetido.png)

### 5.3.2. Listar y consultar pedidos

Se realiza una petición `GET /orders` para obtener todos los pedidos, en orden de creación (el de la lista enlazada), y una petición `GET /orders/{order_id}` para consultar uno concreto. Si el identificador no existe, se devuelve un `404`.

![Listar pedidos](images/listar-pedido.png)

![Consultar pedido](images/listar-pedido-id.png)

![Pedido no encontrado](images/listar-pedido-invalido.png)

## 5.4. Actualización y eliminación de pedidos

### 5.4.1. Actualizar pedido

Se realiza una petición `PATCH /orders/{order_id}` para modificar los `items`. Solo se aplica la diferencia entre las cantidades anteriores y las nuevas, lo que se comprueba consultando de nuevo el stock.

![Actualizar items del pedido](images/update-cantidad-pedido.png)

![Stock tras actualizar los items](images/listar-producto-stock-updated.png)

También se actualiza el estado del pedido (por ejemplo, a `shipped`).

![Actualizar estado del pedido](images/update-status-pedido.png)

Se comprobaron los casos de error: editar los `items` cuando el pedido ya no está en `pending` (`409`), una transición de estado no permitida (`409`), un `PATCH` sin campos (`400`) y un estado inexistente (`422`).

![Transición de estado no permitida](images/invalid-updated.png)

![PATCH sin datos](images/invalid-updated2.png)

![Estado inválido](images/invalid-update-status.png)

### 5.4.2. Cancelar y eliminar pedido

Al cancelar un pedido, el stock se devuelve a los productos.

![Cancelar pedido](images/cancel-pedido.png)

![Stock devuelto tras cancelar](images/listar-producto-delete.png)

Se realiza una petición `DELETE /orders/{order_id}` y la API devuelve un `204`. Como el pedido ya estaba cancelado, el stock no se devuelve por segunda vez. Si se intenta eliminar un pedido que ya no existe, se devuelve un `404`.

![Eliminar pedido](images/delete-pedido.png)

## 5.5. Comprobación de la persistencia en JSON

Mientras se probaba la API, los archivos `data/products.json` y `data/orders.json` se fueron actualizando tras cada cambio.

Para comprobar la deserialización se detuvo el servidor y se volvió a arrancar. Al consultar de nuevo los productos y los pedidos, los datos seguían disponibles, lo que confirma que el BST y la lista enlazada se reconstruyen correctamente desde los archivos.

Al finalizar las pruebas, los dos archivos JSON se dejaron como `[]` para la entrega.

# 6. Observaciones

Durante el desarrollo se han tenido en cuenta la organización del código y la integridad de los datos. Se ha separado la configuración de la lógica y las estructuras de datos de la capa web de modo que el BST y la lista enlazada se encuentran aislados de la FastAPI.

También se han identificado las siguientes limitaciones:

- **IDs reutilizables.** El contador se recalcula al arrancar con el ID más alto existente, por lo que si se elimina el último pedido y se reinicia el servidor, ese ID se reutiliza.
- **Concurrencia.** Si dos peticiones modificaran el stock exactamente a la vez, podrían pisarse. No se ha tratado en este trabajo y es una diferencia real respecto a una base de datos como MySQL.
- **Errores de escritura.** Durante el desarrollo aparecieron errores por nombres mal escritos que Python o Pydantic no avisan de forma evidente (por ejemplo, `strip_whitespace` en lugar de `str_strip_whitespace`, o `NotFundError` en lugar de `NotFoundError`). Se resolvieron con los tests y con búsquedas en el código.

# 7. Conclusiones

El desarrollo de este proyecto ha permitido implementar una API REST con Python y FastAPI utilizando estructuras de datos propias en lugar de una base de datos: un árbol binario de búsqueda para los productos y una lista enlazada para los pedidos con persistencia mediante serialización JSON.

Se han desarrollado los siete endpoints solicitados y se han añadido lógica como la gestión del stock y el flujo de estados de los pedidos. Además, se ha trabajado con la validación de datos mediante Pydantic, la gestión de errores HTTP y la separación del código en capas.

El proyecto ha servido para comprender el funcionamiento interno de estas estructuras y para comparar sus ventajas e inconvenientes con una base de datos. También ha mostrado la importancia de probar cada pieza de forma aislada antes de integrarla, lo que facilitó localizar los errores. En conjunto, proporciona una base sobre la que se podrían incorporar nuevas funcionalidades en el futuro.

# 8. Bibliografía y recursos utilizados

## 8.1. Documentación técnica

- **Python.** Documentación oficial del lenguaje de programación Python.  
  https://docs.python.org/3/

- **FastAPI.** Documentación oficial del framework utilizado para desarrollar la API REST.  
  https://fastapi.tiangolo.com/

- **Pydantic.** Documentación oficial de la biblioteca utilizada para la validación y estructuración de los datos.  
  https://docs.pydantic.dev/

- **Módulo `json` de Python.** Documentación de la biblioteca estándar utilizada para la serialización y deserialización.  
  https://docs.python.org/3/library/json.html

- **python-dotenv.** Documentación de la biblioteca utilizada para cargar las variables de entorno desde el archivo `.env`.  
  https://pypi.org/project/python-dotenv/

- **Bruno.** Documentación de la herramienta utilizada para realizar y comprobar las peticiones a los endpoints de la API.  
  https://docs.usebruno.com/

## 8.2. Uso de inteligencia artificial

Durante el desarrollo del proyecto se ha utilizado **Claude, de Anthropic**, como herramienta de apoyo.

La inteligencia artificial se ha utilizado principalmente para:

- Analizar el enunciado y proponer un orden de realización de la tarea.
- Diseñar la arquitectura modular del proyecto a partir del trabajo anterior.
- Comprender conceptos técnicos como el árbol binario de búsqueda, la lista enlazada y la serialización JSON.
- Obtener ayuda para solucionar errores durante el desarrollo, como los relacionados con el entorno virtual o con erratas.
- Obtener ayuda para la ralización de los tests unitarios.
- Mejorar la organización de la documentación del proyecto.

**Herramienta de inteligencia artificial utilizada:** Claude (Anthropic), https://claude.ai/
