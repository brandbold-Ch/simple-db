
# 🗃️ Guía de Uso — DatabaseManager con shelve

Esta guía explica **cómo usar** la clase `DatabaseManager` para crear una base de datos simple y persistente usando el módulo estándar `shelve` de Python.

---

## 🚀 Instalación y preparación

No necesitas instalar nada externo, ya que `shelve` y `threading` son parte de la biblioteca estándar de Python.

```bash
python --version
# Python 3.10 o superior recomendado
```

---

## 🧱 Paso 1. Crear y seleccionar la base de datos

```python
from database_manager import DatabaseManager

# Crear o recuperar la instancia única
db = DatabaseManager()

# Seleccionar (o crear) una base de datos llamada "usuarios.db"
db.select_db("usuarios")
```

Esto abrirá un archivo llamado `usuarios.db` donde se guardarán los datos.

---

## 🧩 Paso 2. Insertar datos

```python
db.insert_one({"nombre": "Ana", "edad": 25})
db.insert_one({"nombre": "Luis", "edad": 30})
```

Cada registro obtiene una clave automática (`"1"`, `"2"`, ...).

---

## 🔍 Paso 3. Buscar datos

### Buscar un registro específico por su clave

```python
dato = db.find_one("1")
print(dato)
# {'nombre': 'Ana', 'edad': 25}
```

### Buscar varios registros

```python
registros = db.find(limit=5)
print(registros)
# [{'1': {'nombre': 'Ana', 'edad': 25}}, {'2': {'nombre': 'Luis', 'edad': 30}}]
```

---

## ✏️ Paso 4. Actualizar registros

### Actualizar el primero que cumpla una condición

```python
db.update_one({"nombre": "Ana"}, {"edad": 26})
```

### Actualizar varios registros a la vez

```python
db.update_many({"edad": 30}, {"rol": "admin"})
```

---

## 🗑️ Paso 5. Eliminar registros

### Eliminar un registro

```python
db.delete_one({"nombre": "Luis"})
```

### Eliminar todos los registros

```python
db.delete_many()
```

---

## 🧰 Paso 6. Crear una base de datos vacía

```python
db.create_database("productos")
```

Esto genera un archivo `productos.db` vacío.

---

## 🔒 Concurrencia y sincronización

- La clase usa `threading.Lock()` para evitar conflictos en inserciones simultáneas.
- Se usa `writeback=True`, por lo que debes llamar a `db.sync()` (ya incluido internamente) para asegurar que los datos se escriban en disco.

---

## 💡 Ejemplo completo

```python
from database_manager import DatabaseManager

db = DatabaseManager()
db.select_db("demo")

# Insertar registros
db.insert_one({"nombre": "Ana", "edad": 25})
db.insert_one({"nombre": "Luis", "edad": 30})

# Leer
print(db.find())

# Actualizar
db.update_one({"nombre": "Ana"}, {"edad": 26})

# Eliminar
db.delete_one({"nombre": "Luis"})

# Ver todos los datos restantes
print(db.find())

# Eliminar todo
db.delete_many()
```

---

## 🧾 Resumen rápido de métodos

| Método | Descripción | Ejemplo |
|---------|--------------|----------|
| `select_db(name)` | Selecciona/crea una base de datos | `db.select_db("test")` |
| `insert_one(data)` | Inserta un documento | `db.insert_one({...})` |
| `find_one(key)` | Busca por ID | `db.find_one("1")` |
| `find(limit)` | Lista los primeros registros | `db.find(10)` |
| `update_one(where, data)` | Actualiza el primer match | `db.update_one({...}, {...})` |
| `update_many(where, data)` | Actualiza todos los matches | `db.update_many({...}, {...})` |
| `delete_one(where)` | Elimina el primer match | `db.delete_one({...})` |
| `delete_many(where=None)` | Elimina todos o los que cumplan | `db.delete_many()` |
| `create_database(name)` | Crea una base vacía | `db.create_database("test")` |

---