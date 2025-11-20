# Sistema de Donaciones y Voluntariado

Este es un sistema web desarrollado con Flask y SQLite para gestionar donaciones y voluntariado.

## Características

- **Gestión de Donaciones**: Registro de donaciones con categoría, descripción, marca, cantidad y unidad de medición
- **Gestión de Voluntariado**: Registro de voluntarios en diferentes programas
- **Base de datos SQLite**: Almacenamiento local de datos
- **Interfaz web responsive**: Navegación fácil entre secciones
- **Sistema de autenticación**: Panel de administración protegido
- **Validaciones completas**: Campos obligatorios, límites de longitud, formato de email
- **Prevención de duplicados**: No permite voluntarios duplicados en el mismo programa
- **Mensajes informativos**: Feedback claro para el usuario

## Estructura de la Base de Datos

### Tablas principales:
- **Usuario**: Información de usuarios (donantes y voluntarios)
- **Donacion**: Registro de donaciones realizadas
- **Programa**: Programas de voluntariado disponibles
- **Voluntariado**: Registro de voluntarios en programas

## Instalación y Ejecución

### Opción 1: Ejecutar directamente
1. Haz doble clic en `run_app.bat`
2. El servidor se iniciará en `http://localhost:5000`

### Opción 2: Línea de comandos
1. Abre PowerShell en esta carpeta
2. Ejecuta: `.venv\Scripts\python.exe APP.py`
3. Visita `http://localhost:5000` en tu navegador

### Inicializar datos de ejemplo
Para agregar datos de ejemplo a la base de datos:
```
.venv\Scripts\python.exe init_db.py
```

## Validaciones Implementadas

### **Donaciones:**
- **Categoría**: Obligatorio, 2-50 caracteres
- **Descripción**: Opcional, máximo 500 caracteres
- **Marca**: Opcional, máximo 50 caracteres
- **Cantidad**: Opcional, número positivo (1-999,999)
- **Unidad de medición**: Opcional, máximo 20 caracteres
- **Nombre donante**: Opcional, solo letras y espacios, 2-80 caracteres

### **Voluntariado:**
- **Nombre**: Obligatorio, solo letras y espacios, 2-80 caracteres
- **Email**: Obligatorio, formato válido, único, máximo 120 caracteres
- **Programa**: Obligatorio, 3-80 caracteres
- **Rol**: Opcional, máximo 50 caracteres
- **Duplicados**: No permite el mismo voluntario en el mismo programa

### **Login Administrador:**
- **Usuario**: Obligatorio, máximo 50 caracteres
- **Contraseña**: Obligatorio, máximo 100 caracteres

## Uso del Sistema

1. **Página Principal**: Navegación entre Donaciones, Voluntariado y Panel de Administración
2. **Donaciones**: 
   - Registra nuevas donaciones
   - Visualiza donaciones existentes
   - Opcional: asociar donación a un usuario
3. **Voluntariado**:
   - Registra nuevos voluntarios
   - Crea nuevos programas automáticamente
   - Visualiza voluntarios y programas
4. **Panel de Administración** 🔒:
   - **Acceso restringido con login**
   - **Usuario:** `admin`
   - **Contraseña:** `admin123`
   - Vista completa de toda la base de datos
   - Estadísticas del sistema

## Archivos Importantes

- `APP.py`: Aplicación principal Flask
- `donaciones_voluntariado.db`: Base de datos SQLite (se crea automáticamente)
- `templates/`: Plantillas HTML
- `requirements.txt`: Dependencias Python
- `init_db.py`: Script para inicializar datos de ejemplo

## Tecnologías Utilizadas

- Flask: Framework web
- SQLAlchemy: ORM para base de datos
- SQLite: Base de datos
- HTML/CSS: Frontend
