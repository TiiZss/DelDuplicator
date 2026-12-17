# Troubleshooting

## 1) El comando `graft` no funciona

Sintoma:

- `graft` no es reconocido en terminal.

Accion:

- En algunos checkouts puede no estar disponible `graft/`.
- Si existe `graft/`, usarla como mapa local.
- Si no existe `graft/`, usar `AGENTS.md` como guia y configurar el servidor MCP en `.mcp.json`.

## 2) Errores de codificacion (cp1252 vs UTF-8)

Sintoma:

- Caracteres corruptos o errores por cp1252.

Accion:

- Forzar UTF-8 en lectura/escritura de archivos.
- Reconfigurar stdout/stderr en scripts Python cuando aplique.
- Ejecutar scripts con uv cuando existan dependencias externas.

## 3) Bloqueos de SQLite (database locked)

Sintoma:

- Error de base de datos bloqueada durante operaciones intensivas.

Accion:

- Separar cursores de lectura y escritura.
- Evitar UPDATE directo sobre cursor que itera SELECT.
- Cargar resultados en memoria antes de modificar filas.

## 4) Carpetas vacías que no desaparecen

Sintoma:

- Tras limpiar duplicados siguen quedando carpetas, o `--borrar-vacias` no borra alguna.

Accion:

- La opción no borra la carpeta que se está escaneando, aunque quede vacía.
- No entra en la carpeta de `--mover` ni en directorios de sistema o de herramientas (`.git`, `node_modules`, `.venv`, etc.).
- Una carpeta con `delduplicator.db` no está vacía y se conserva.
- En simulación de archivos (sin `--borrar` ni `--mover`), solo se eliminan las carpetas que ya estaban vacías. Las que se vacían al quitar duplicados desaparecen en una pasada real con la opción activa.

## 5) Recuperacion tras mover duplicados

Sintoma:

- Se movieron archivos por error.

Accion:

- Usar restore.py con el log de restauracion disponible.
- Verificar rutas origen/destino antes de restaurar.
