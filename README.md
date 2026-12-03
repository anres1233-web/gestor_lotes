# Registro de lotes de semillas

Backend en FastAPI con MySQL. La carpeta raíz del proyecto se llama `registro_lotes`.

## Abrir el proyecto en otro PC

En Windows necesitas Git, Python 3.11 o superior y un servidor MySQL 8.0.16 o superior en ejecución. Para crear el frontend, instala también una versión LTS de Node.js compatible con Vite.

Si ya tienes el repositorio en GitHub, abre su página, copia la URL HTTPS desde **Code** y reemplaza `URL_DEL_REPOSITORIO`:

```powershell
git clone URL_DEL_REPOSITORIO registro_lotes
cd registro_lotes
```

Si GitHub sigue pendiente, lleva el archivo `registro_lotes.bundle` al otro equipo y abre PowerShell en la carpeta que contiene ese archivo. El bundle conserva el historial Git:

```powershell
git clone .\registro_lotes.bundle registro_lotes
cd registro_lotes
```

El entorno de Python, las credenciales y los datos de MySQL son locales a cada equipo. Los pasos siguientes crean una base vacía. Para trasladar lotes existentes, exporta e importa la base con MySQL Workbench.

## Preparar MySQL

Desde la raíz ejecuta el esquema con un usuario administrador de MySQL. PowerShell no usa la redirección de entrada de MySQL directamente, por eso el comando invoca CMD:

```powershell
cmd /c "mysql -u root -p < backend\schema.sql"
mysql -u root -p
```

En la consola de MySQL, crea el usuario de la aplicación. Reemplaza `TU_CONTRASENA_LOCAL` por una contraseña propia. Si ya existe el usuario, conserva su contraseña y ejecuta solo el `GRANT`.

```sql
CREATE USER 'semillas_app'@'127.0.0.1' IDENTIFIED BY 'TU_CONTRASENA_LOCAL';
GRANT SELECT, INSERT, DELETE ON registro_semillas.* TO 'semillas_app'@'127.0.0.1';
EXIT;
```

Si el comando `mysql` no está en el PATH, puedes ejecutar el contenido de `backend/schema.sql` y estas sentencias desde MySQL Workbench. En ese caso omite `EXIT`.

## Levantar la API

Desde la raíz, crea la configuración local:

```powershell
cd backend
Copy-Item .env.example .env
notepad .env
```

En `.env`, completa `MYSQL_PASSWORD` con la contraseña del usuario anterior y ajusta el puerto si tu instalación utiliza otro. Guarda el archivo y ejecuta:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

Abre [Swagger UI](http://127.0.0.1:8000/docs).

| Método | Ruta | Resultado |
| --- | --- | --- |
| GET | `/lotes` | Devuelve los lotes o `[]` si el inventario está vacío. |
| POST | `/lotes` | Devuelve `201` y el lote con su ID. Devuelve `422` si los datos son inválidos. |
| DELETE | `/lotes/{lote_id}` | Devuelve `204` al eliminar o `404` si el lote no existe. |

Ejemplo para probar el POST:

```json
{
  "cultivo": "Fríjol",
  "area_m2": 12.5,
  "descripcion": "Lote recibido en el vivero",
  "cantidad_semillas": 40
}
```

## Crear el frontend en React

Con la API en marcha, abre otra terminal de PowerShell en la raíz `registro_lotes`.

```powershell
npm create vite@latest frontend -- --template react
cd frontend
npm install
npm run dev -- --port 5173 --strictPort
```

Abre [Vite](http://localhost:5173) y empieza en `frontend/src/App.jsx`. La API ya acepta los orígenes locales de Vite en el puerto 5173.

1. Al cargar la página, usa `GET http://127.0.0.1:8000/lotes` para llenar la lista.
2. Crea un formulario con los cuatro campos del JSON de ejemplo. Convierte el área y la cantidad a números y envía el JSON a `POST /lotes` con el encabezado `Content-Type: application/json`.
3. Agrega un botón **Retirar** para llamar a `DELETE /lotes/{id}`. Si la respuesta es `204`, vuelve a cargar la lista sin intentar leer un cuerpo JSON.
4. Actualiza la lista tras un registro exitoso y muestra un mensaje cuando falle una operación.
5. Para las evidencias, prueba el lote de fríjol con 40 semillas, el rechazo de cantidad cero, el retiro y la eliminación de un ID inexistente. Recarga la página después de registrar y retirar para comprobar la persistencia.

## Subir a GitHub

Crea un [repositorio vacío](https://github.com/new) llamado `registro_lotes`. Deja sin marcar las opciones de README, licencia y .gitignore. Desde PowerShell, en la carpeta del proyecto, reemplaza `TU_USUARIO` por tu usuario y ejecuta:

```powershell
git remote add origin https://github.com/TU_USUARIO/registro_lotes.git
git push -u origin main
```

Si Git solicita iniciar sesión, completa la autenticación en el navegador. Luego recarga el repositorio en GitHub para ver el código y el historial.