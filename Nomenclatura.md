# Guía de Nomenclatura

##snake_case: Forma Sugerida

## 1. Variables y Atributos (Python, backend)
- snake_case: `nombre_usuario`, `id_rol`, `email`
- Modelos SQLAlchemy: `nombre`, `apellido_paterno`, `id_unidad_academica`

## 2. Campos de formularios y nombres en HTML/JS
- snake_case igual que en backend: `<input name="apellido_paterno">`
- Así, en backend: `request.form['apellido_paterno']`

## 3. Funciones y métodos
- Python: snake_case (`validar_usuario_existente`)
- JavaScript: camelCase (`sugerirUsuario`, `validarFormulario`)

## 4. Clases
- PascalCase: `CatAltaUsuario`, `User`, `LoginForm`

## 5. Rutas y endpoints
- Minúsculas y guiones bajos: `/alta_usuario`, `/recuperar_contrasena`

## 6. Base de datos
- Tablas: PascalCase o snake_case, (`cat_alta_usuario` o `Cat_Alta_Usuario`)
- Columnas: snake_case (`id_usuario`, `email`)

## 7. Archivos y carpetas
- snake_case para Python: `registro.py`, `crud_usuarios.py`
- Minúsculas para carpetas: `templates/`, `static/`

---

## Ejemplo de correspondencia campo a campo

| Frontend (HTML/JS)      | Backend (Python)         | Base de datos (SQL)      |
|-------------------------|--------------------------|--------------------------|
| `nombre`                | `nombre`                 | `nombre`                 |
| `apellido_paterno`      | `apellido_paterno`       | `apellido_paterno`       |
| `apellido_materno`      | `apellido_materno`       | `apellido_materno`       |
| `usuario`               | `usuario`                | `usuario`                |
| `contrasena`            | `contrasena`             | `contrasena`             |
| `email`                 | `email`                  | `email`                  |
| `unidad`                | `unidad`                 | `id_unidad_academica`    |
| `rol`                   | `rol`                    | `id_rol`                 |

