# Agenda de Contactos

Sistema completo de gestión de contactos con funcionalidades CRUD y búsqueda avanzada.

## Características
- Ver todos los contactos con información completa
- Agregar nuevos contactos (nombre, teléfono, email)
- Buscar contactos por nombre (búsqueda parcial)
- Eliminar contactos
- **Editar contactos existentes** (con opción de mantener datos actuales)
- Función reutilizable para mostrar contactos
- Validación de entradas
- Manejo de errores completo

## Funcionalidades
### 1. Ver contactos
Muestra lista completa con nombre, teléfono y email de cada contacto.

### 2. Agregar contacto
Permite ingresar un nuevo contacto con todos sus datos.

### 3. Buscar contacto
Búsqueda inteligente por nombre (no requiere coincidencia exacta).

### 4. Eliminar contacto
Elimina contactos seleccionados por número, con confirmación del nombre eliminado.

### 5. Editar contacto
Permite modificar cualquier campo de un contacto. Si presionas Enter, el dato no se modifica.

## Cómo usar
```
python agenda_de_contactos.py
```

## Conceptos aplicados
- Listas de diccionarios
- Operaciones CRUD completas (Create, Read, Update, Delete)
- Funciones personalizadas (mostrar_contacto)
- Búsqueda con operador `in`
- Enumerate con índices
- Match/case para menús
- Manejo de excepciones
- Validación de rangos
- Condicionales para edición opcional
- Flag booleano (encontrado)