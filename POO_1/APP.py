from flask import Flask, render_template, request, redirect, flash, session
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os
import re
from werkzeug.security import generate_password_hash, check_password_hash
from sqlalchemy.exc import IntegrityError
from urllib.parse import quote_plus
import pyodbc
from flask_migrate import Migrate
#
# Imprime los drivers disponibles
print(pyodbc.drivers())

app = Flask(__name__)

# Cadena de conexión con Windows Authentication
cadena = quote_plus(
    "DRIVER={ODBC Driver 17 for SQL Server};SERVER=CORAL;DATABASE=BEC;Trusted_Connection=yes"
)
app.config['SQLALCHEMY_DATABASE_URI'] = f"mssql+pyodbc:///?odbc_connect={cadena}"

db = SQLAlchemy(app)


with app.app_context():
    print("Base de datos conectada a:", db.engine.url)

migrate = Migrate(app, db)
migrate = Migrate(app, db)
# -----------------------------------Credenciales del administrador
ADMIN_USERNAME = 'admin'
ADMIN_PASSWORD = 'admin123'

app.secret_key = 'tu_clave_super_secreta_123'


# ------------------- MODELOS -------------------
class Usuario(db.Model):
    __tablename__ = 'usuarios' 

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(80), nullable=False)
    alias = db.Column(db.String(80), nullable=True)
    edad = db.Column(db.Integer, nullable=True)
    genero = db.Column(db.String(20), nullable=True)
    nacionalidad = db.Column(db.String(50), nullable=True)
    cp = db.Column(db.String(10), nullable=True)
    colonia = db.Column(db.String(80), nullable=True)
    calle = db.Column(db.String(80), nullable=True)
    num_int = db.Column(db.String(10), nullable=True)
    num_ext = db.Column(db.String(10), nullable=True)
    estado = db.Column(db.String(50), nullable=True)
    pais = db.Column(db.String(50), nullable=True)
    email = db.Column(db.String(120), unique=True, nullable=True)
    password_hash = db.Column(db.String(512), nullable=False)
    is_admin = db.Column(db.Boolean, default=False)


    # Relaciones corregidas
    donaciones = db.relationship('Donacion', backref='usuario', lazy=True)
    voluntariados = db.relationship('Voluntariado', backref='usuario', lazy=True)
    
class Donacion(db.Model):
    __tablename__ = 'donaciones'
    id = db.Column(db.Integer, primary_key=True)
    categoria = db.Column(db.String(50), nullable=False)
    descripcion = db.Column(db.String(500), nullable=True)
    marca = db.Column(db.String(50), nullable=True)
    cantidad = db.Column(db.Integer, nullable=True)
    unidad_medicion = db.Column(db.String(20), nullable=True)
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuarios.id'), nullable=True)
    fecha_donacion = db.Column(db.DateTime, default=datetime.utcnow)

class Programa(db.Model):
    __tablename__ = 'programas'  # ← esta línea es esencial

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    descripcion = db.Column(db.String(500), nullable=True)
    organizacion = db.Column(db.String(100), nullable=True)
    ubicacion = db.Column(db.String(100), nullable=True)
    fecha_evento = db.Column(db.String(20), nullable=True)
    horario_evento = db.Column(db.String(20), nullable=True)
    limite_participantes = db.Column(db.Boolean, default=False)
    num_participantes = db.Column(db.Integer, nullable=True)

    voluntariados = db.relationship('Voluntariado', backref='programa', lazy=True)

class Voluntariado(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nom_usuario = db.Column(db.String(80), nullable=True)
    correo = db.Column(db.String(120), nullable=True)
    nom_programas = db.Column(db.String(100), nullable=True)
    rol = db.Column(db.String(50), nullable=True)

    usuario_id = db.Column(db.Integer, db.ForeignKey('usuarios.id'), nullable=True)
    programa_id = db.Column(db.Integer, db.ForeignKey('programas.id'), nullable=True)

    fecha_registro = db.Column(db.DateTime, default=datetime.utcnow)

# --------- VALIDACIÓN DE EMAIL ---------
def validar_email(email):
    # Validación básica de formato de email
    patron = r'^\S+@\S+\.\S+$'
    return re.match(patron, email) is not None

# ------------------- CRUD ADMIN USUARIOS -------------------


def admin_usuarios():
    if not admin_required():
        flash('Debes iniciar sesión como administrador.', 'error')
        return redirect('/login')
    
    usuarios = Usuario.query.all()  
    return render_template('admin_usuarios.html', usuarios=usuarios)

def admin_usuarios_create():
    if not admin_required():
        flash('Debes iniciar sesión como administrador.', 'error')
        return redirect('/login')
    nombre = request.form.get('nombre', '').strip()
    alias = request.form.get('alias', '').strip()
    edad = request.form.get('edad', '').strip()
    genero = request.form.get('genero', '').strip()
    nacionalidad = request.form.get('nacionalidad', '').strip()
    cp = request.form.get('cp', '').strip()
    colonia = request.form.get('colonia', '').strip()
    calle = request.form.get('calle', '').strip()
    num_int = request.form.get('num_int', '').strip()
    num_ext = request.form.get('num_ext', '').strip()
    estado = request.form.get('estado', '').strip()
    pais = request.form.get('pais', '').strip()
    email = request.form.get('email', '').strip()
    password = request.form.get('password', '').strip()
    password2 = request.form.get('password2', '').strip()

    errores = []
    if not nombre:
        errores.append('El nombre completo es obligatorio.')
    if not alias:
        errores.append('El alias es obligatorio.')
    if not edad or not edad.isdigit() or int(edad) < 0:
        errores.append('Edad obligatoria y debe ser válida.')
    if not genero:
        errores.append('El género es obligatorio.')
    if not nacionalidad:
        errores.append('La nacionalidad es obligatoria.')
    if not pais:
        errores.append('El país es obligatorio.')
    if not estado:
        errores.append('El estado es obligatorio.')
    if not cp:
        errores.append('El código postal es obligatorio.')
    if not email:
        errores.append('El correo electrónico es obligatorio.')
    if not password or not password2:
        errores.append('Debes ingresar y confirmar la contraseña.')
    if password != password2:
        errores.append('Las contraseñas no coinciden.')
    if Usuario.query.filter_by(alias=alias).first():
        errores.append('El alias ya está registrado.')
    if Usuario.query.filter_by(email=email).first():
        errores.append('El correo ya está registrado.')

    if errores:
        for error in errores:
            flash(error, 'error')
        return render_template('admin_usuarios.html')

    usuario = Usuario(
        nombre=nombre,
        alias=alias,
        edad=int(edad),
        genero=genero,
        nacionalidad=nacionalidad,
        cp=cp,
        colonia=colonia or None,
        calle=calle or None,
        num_int=num_int or None,
        num_ext=num_ext or None,
        estado=estado,
        pais=pais,
        email=email,
        password_hash=generate_password_hash(password),
        is_admin=False
    )
    db.session.add(usuario)
    db.session.commit()
    flash('¡Usuario registrado exitosamente!', 'success')
    return redirect('/admin/usuarios')






# Registrar las rutas después de definir 'app'
app.add_url_rule('/admin/usuarios', view_func=admin_usuarios, methods=['GET'])
app.add_url_rule('/admin/usuarios/create', view_func=admin_usuarios_create, methods=['POST'])

# ------------------- CRUD ADMIN VOLUNTARIADOS -------------------
@app.route('/admin/voluntariados', methods=['GET'])
def admin_voluntariados():
    if not admin_required():
        flash('Debes iniciar sesión como administrador.', 'error')
        return redirect('/login')
    voluntariados = Voluntariado.query.order_by(Voluntariado.id.desc()).all()
    return render_template('admin_voluntariados.html', voluntariados=voluntariados)

# Crear o actualizar voluntariado
@app.route('/admin/voluntariados/create', methods=['POST'])
def admin_voluntariados_create():
    if not admin_required():
        flash('Debes iniciar sesión como administrador.', 'error')
        return redirect('/login')
    form = request.form
    id_ = form.get('id')
    nom_usuario = form.get('nom_usuario')
    correo = form.get('correo')
    nom_programas = form.get('nom_programas')
    rol = form.get('rol')
    if id_:
        voluntario = Voluntariado.query.get(id_)
        if voluntario:
            voluntario.nom_usuario = nom_usuario
            voluntario.correo = correo
            voluntario.nom_programas = nom_programas
            voluntario.rol = rol
            db.session.commit()
            flash('Voluntariado actualizado correctamente.', 'success')
        else:
            nuevo = Voluntariado(id=id_, nom_usuario=nom_usuario, correo=correo, nom_programas=nom_programas, rol=rol)
            db.session.add(nuevo)
            try:
                db.session.commit()
                flash('Voluntariado creado con ID personalizado.', 'success')
            except IntegrityError:
                db.session.rollback()
                flash('Error: El ID ya existe.', 'error')
    else:
        nuevo = Voluntariado(nom_usuario=nom_usuario, correo=correo, nom_programas=nom_programas, rol=rol)
        db.session.add(nuevo)
        db.session.commit()
        flash('Voluntariado creado correctamente.', 'success')
    return redirect('/admin/voluntariados')

# Editar (rellena el formulario con los datos del voluntariado)
@app.route('/admin/voluntariados/edit', methods=['POST'])
def admin_voluntariados_edit():
    if not admin_required():
        flash('Debes iniciar sesión como administrador.', 'error')
        return redirect('/login')
    id_ = request.form.get('id')
    voluntariados = Voluntariado.query.order_by(Voluntariado.id.desc()).all()
    voluntario = Voluntariado.query.get(id_)
    return render_template('admin_voluntariados.html', voluntariados=voluntariados, edit_voluntario=voluntario)

# Eliminar voluntariado
@app.route('/admin/voluntariados/delete', methods=['POST'])
def admin_voluntariados_delete():
    if not admin_required():
        flash('Debes iniciar sesión como administrador.', 'error')
        return redirect('/login')
    id_ = request.form.get('id')
    voluntario = Voluntariado.query.get(id_)
    if voluntario:
        db.session.delete(voluntario)
        db.session.commit()
        flash('Voluntariado eliminado correctamente.', 'success')
    else:
        flash('Voluntariado no encontrado.', 'error')
    return redirect('/admin/voluntariados')

# ------------------- CRUD ADMIN DONACIONES -------------------
@app.route('/admin/donaciones', methods=['GET'])
def admin_donaciones():
    if not admin_required():
        flash('Debes iniciar sesión como administrador.', 'error')
        return redirect('/login')
    donaciones = Donacion.query.order_by(Donacion.id.desc()).all()
    return render_template('admin_donaciones.html', donaciones=donaciones)

@app.route('/admin/donaciones/create', methods=['POST'])
def admin_donaciones_create():
    if not admin_required():
        flash('Debes iniciar sesión como administrador.', 'error')
        return redirect('/login')

    form = request.form
    nom_usuario = form.get('nom_usuario')
    categoria = form.get('categoria')
    descripcion = form.get('descripcion')
    marca = form.get('marca')
    cantidad = form.get('cantidad')
    unidad_medicion = form.get('unidad_medicion')

    usuario = Usuario.query.filter(
        (Usuario.nombre == nom_usuario) | (Usuario.alias == nom_usuario)
    ).first()

    if not usuario:
        flash('Usuario no encontrado. Verifica el nombre o alias.', 'error')
        return redirect('/admin/donaciones')

    try:
        nueva_donacion = Donacion(
            categoria=categoria,
            descripcion=descripcion,
            marca=marca,
            cantidad=int(cantidad),
            unidad_medicion=unidad_medicion,
            usuario_id=usuario.id
        )
        db.session.add(nueva_donacion)
        db.session.commit()

        mensaje_exito = "Nueva donación creada/agregada correctamente."
        donaciones = Donacion.query.all()

        return render_template('admin_donaciones.html',
                               donaciones=donaciones,
                               mensaje_exito=mensaje_exito)

    except Exception as e:
        db.session.rollback()
        mensaje_error = f"Error al guardar la donación: {str(e)}"
        donaciones = Donacion.query.all()

        return render_template('admin_donaciones.html',
                               donaciones=donaciones,
                               mensaje_error=mensaje_error)



# --- MODIFICAR DONACIÓN ---
def admin_donaciones_modificar():
    if not admin_required():
        flash('Debes iniciar sesión como administrador.', 'error')
        return redirect('/login')

    if request.method == 'GET':
        id_modificar = request.args.get('id_modificar')
        donaciones = Donacion.query.order_by(Donacion.id.desc()).all()
        donacion_modificar = Donacion.query.get(id_modificar) if id_modificar else None
        return render_template('admin_donaciones.html', donaciones=donaciones, donacion_modificar=donacion_modificar)

    # POST: modificar
    id_ = request.form.get('id')
    nom_usuario = request.form.get('nom_usuario')
    categoria = request.form.get('categoria')
    descripcion = request.form.get('descripcion')
    marca = request.form.get('marca')
    cantidad = request.form.get('cantidad')
    unidad_medicion = request.form.get('unidad_medicion')

    usuario = None
    if nom_usuario:
        usuario = Usuario.query.filter((Usuario.nombre == nom_usuario) | (Usuario.alias == nom_usuario)).first()
        if not usuario:
            base_email = f"{nom_usuario.replace(' ', '_').lower()}@noemail.com"
            email = base_email
            contador = 1
            while Usuario.query.filter_by(email=email).first():
                email = f"{nom_usuario.replace(' ', '_').lower()}_{contador}@noemail.com"
                contador += 1
            usuario = Usuario(
                nombre=nom_usuario,
                alias=nom_usuario,
                edad=18,
                genero='No especificado',
                nacionalidad='No especificado',
                cp='00000',
                colonia='No especificado',
                calle='No especificado',
                num_int='S/N',
                num_ext='S/N',
                estado='No especificado',
                pais='No especificado',
                email=email,
                password_hash=generate_password_hash('defaultpassword'),
                is_admin=False
            )
            db.session.add(usuario)
            db.session.flush()

    usuario_id = usuario.id if usuario else None
    donacion = Donacion.query.get(id_)
    if donacion:
        donacion.categoria = categoria
        donacion.descripcion = descripcion
        donacion.marca = marca
        donacion.cantidad = cantidad if cantidad else None
        donacion.unidad_medicion = unidad_medicion
        donacion.usuario_id = usuario_id
        db.session.commit()
        flash('Donación modificada correctamente.', 'success')
    else:
        flash('No se encontró la donación para modificar.', 'error')

    return redirect('/admin/donaciones')

# --- ELIMINAR DONACIÓN ---
@app.route('/admin/donaciones/eliminar', methods=['GET', 'POST'])
def admin_donaciones_eliminar():
    if not admin_required():
        flash('Debes iniciar sesión como administrador.', 'error')
        return redirect('/login')

    if request.method == 'GET':
        id_eliminar = request.args.get('id_eliminar')
        donaciones = Donacion.query.order_by(Donacion.id.desc()).all()
        donacion_eliminar = Donacion.query.get(id_eliminar) if id_eliminar else None
        return render_template('admin_donaciones.html', donaciones=donaciones, donacion_eliminar=donacion_eliminar)

    # POST: eliminar
    id_ = request.form.get('id')
    donacion = Donacion.query.get(id_)
    if donacion:
        db.session.delete(donacion)
        db.session.commit()
        flash('Donación eliminada correctamente.', 'success')
    else:
        flash('No se encontró la donación para eliminar.', 'error')

    return redirect('/admin/donaciones')

# --- Registrar rutas ---
app.add_url_rule('/admin/donaciones/modificar', view_func=admin_donaciones_modificar, methods=['GET', 'POST'])
app.add_url_rule('/admin/donaciones/eliminar', view_func=admin_donaciones_eliminar, methods=['GET', 'POST'])

# --------- FUNCIONES DE VALIDACIÓN SIMPLES ---------

def validar_datos_donacion(form_data):
    errores = []
    categoria = form_data.get('categoria', '').strip()
    if not categoria:
        errores.append('La categoría es obligatoria.')
    if len(categoria) > 50:
        errores.append('La categoría no puede exceder 50 caracteres.')
    nom_usuario = form_data.get('nom_usuario', '').strip()
    if nom_usuario and len(nom_usuario) > 80:
        errores.append('El nombre o alias no puede exceder 80 caracteres.')
    marca = form_data.get('marca', '').strip()
    if marca and len(marca) > 50:
        errores.append('La marca no puede exceder 50 caracteres.')
    unidad = form_data.get('unidad_medicion', '').strip()
    if unidad and len(unidad) > 20:
        errores.append('La unidad de medición no puede exceder 20 caracteres.')
    descripcion = form_data.get('descripcion', '').strip()
    if descripcion and len(descripcion) > 500:
        errores.append('La descripción no puede exceder 500 caracteres.')
    cantidad = form_data.get('cantidad', '').strip()
    if cantidad:
        try:
            cantidad_int = int(cantidad)
            if cantidad_int < 1 or cantidad_int > 999999:
                errores.append('La cantidad debe ser entre 1 y 999999.')
        except ValueError:
            errores.append('La cantidad debe ser un número válido.')
    return errores

def validar_nombre_persona(nombre):
    if not nombre:
        return False, 'El nombre es obligatorio.'
    if len(nombre) < 2:
        return False, 'El nombre debe tener al menos 2 caracteres.'
    if len(nombre) > 80:
        return False, 'El nombre no puede exceder 80 caracteres.'
    return True, ''

def validar_longitud_texto(texto, min_len, max_len):
    if not texto:
        return False, f'Debe tener al menos {min_len} caracteres.'
    if len(texto) < min_len:
        return False, f'Debe tener al menos {min_len} caracteres.'
    if len(texto) > max_len:
        return False, f'No puede exceder {max_len} caracteres.'
    return True, ''

def validar_datos_voluntariado(form_data):
    # Valida todos los datos de un voluntariado
    errores = []
    
    # Validar nombre (obligatorio)
    nombre = form_data.get('nom_usuario', '').strip()
    valido, mensaje = validar_nombre_persona(nombre)
    if not valido:
        errores.append(f"Nombre: {mensaje}")
    
    # Validar email (obligatorio y formato válido)
    email = form_data.get('correo', '').strip()
    if not email:
        errores.append("Email: Es obligatorio")
    elif not validar_email(email):
        errores.append("Email: Formato inválido (ejemplo: usuario@dominio.com)")
    elif len(email) > 120:
        errores.append("Email: No puede exceder 120 caracteres")
    
    # Validar nombre del programa (obligatorio)
    programa = form_data.get('nom_programas', '').strip()
    valido, mensaje = validar_longitud_texto(programa, 3, 80)
    if not valido:
        errores.append(f"Programa: {mensaje}")
    
    # Validar rol (opcional pero con límite)
    rol = form_data.get('rol', '').strip()
    if rol and len(rol) > 50:
        errores.append("Rol: No puede exceder 50 caracteres")
    
    return errores


with app.app_context():
    db.create_all()

# Página principal
@app.route('/')
def index():
    return render_template('index.html')

# Página de Login
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()
        
        # Validaciones básicas
        if not username:
            flash('El usuario es obligatorio.', 'error')
            return render_template('login.html')
        
        if not password:
            flash('La contraseña es obligatoria.', 'error')
            return render_template('login.html')
        
        if len(username) > 50:
            flash('El usuario no puede exceder 50 caracteres.', 'error')
            return render_template('login.html')
        
        if len(password) > 100:
            flash('La contraseña no puede exceder 100 caracteres.', 'error')
            return render_template('login.html')
        
        # Verificar credenciales
        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
            session['admin_logged_in'] = True
            session['admin_username'] = username
            flash('¡Acceso autorizado! Bienvenido al panel de administración.', 'success')
            return redirect('/admin')
        else:
            flash('Usuario o contraseña incorrectos.', 'error')
    
    return render_template('login.html')


@app.route('/logout')
def logout():
    session.pop('admin_logged_in', None)
    flash('Has cerrado sesión correctamente.', 'info')
    return redirect('/')


def admin_required():
    return session.get('admin_logged_in', False)

# Página de Donaciones
@app.route('/donaciones', methods=['GET', 'POST'])
def donaciones():
    if request.method == 'POST':
        # Validar datos del formulario
        errores = validar_datos_donacion(request.form)
        
        if errores:
            # Mostrar errores de validación
            for error in errores:
                flash(error, 'error')
            return redirect('/donaciones')
        
        try:
            # Buscar o crear usuario por nombre
            nombre_usuario = request.form.get('nom_usuario', '').strip()
            usuario = None
            
            if nombre_usuario:
                # Verificar si ya existe un usuario con este nombre
                usuario = Usuarios.query.filter_by(nombre=nombre_usuario).first()
                if not usuario:
                    # Crear nuevo usuario
                    usuario = Usuarios(nombre=nombre_usuario)
                    db.session.add(usuario)
                    db.session.flush()  # Para obtener el ID sin hacer commit completo
            
            # Crear nueva donación
            cantidad_valor = request.form.get('cantidad', '')
            cantidad_final = int(cantidad_valor) if cantidad_valor else None
            
            nueva_donacion = Donaciones(
                categoria=request.form.get('categoria', '').strip(),
                descripcion=request.form.get('descripcion', '').strip() or None,
                marca=request.form.get('marca', '').strip() or None,
                cantidad=cantidad_final,
                unidad_medicion=request.form.get('unidad_medicion', '').strip() or None,
                usuario_id=usuario.id if usuario else None
            )
            
            db.session.add(nueva_donacion)
            db.session.commit()
            
            mensaje_exito = '¡Donación registrada exitosamente!'
            if usuario and not Usuarios.query.filter_by(nombre=nombre_usuario).first():
                mensaje_exito += f' Usuario "{nombre_usuario}" creado automáticamente.'
            
            flash(mensaje_exito, 'success')
            
        except Exception as e:
            db.session.rollback()
            flash(f'Error al registrar la donación: {str(e)}', 'error')
        
        return redirect('/donaciones')
    
    # Obtener todas las donaciones para mostrar
    donaciones_list = Donaciones.query.order_by(Donaciones.fecha_donacion.desc()).all()
    return render_template('donaciones.html', donaciones=donaciones_list)

# Página de Voluntariado
@app.route('/voluntariado', methods=['GET', 'POST'])
def voluntariado():
    if request.method == 'POST':
        # Validar datos del formulario
        errores = validar_datos_voluntariado(request.form)
        
        if errores:
            # Mostrar errores de validación
            for error in errores:
                flash(error, 'error')
            return redirect('/voluntariado')
        
        try:
            # Obtener datos del formulario
            nombre_usuario = request.form.get('nom_usuario', '').strip()
            email = request.form.get('correo', '').strip()
            nombre_programa = request.form.get('nom_programas', '').strip()
            rol = request.form.get('rol', '').strip()
            
            # Verificar si ya existe un usuario con este email
            usuario_existente = Usuarios.query.filter_by(email=email).first()
            
            if usuario_existente:
                # Verificar si el nombre coincide
                if usuario_existente.nombre.lower() != nombre_usuario.lower():
                    flash(f'El email {email} ya está registrado con otro nombre: {usuario_existente.nombre}', 'error')
                    return redirect('/voluntariado')
                usuario = usuario_existente
            else:
                # Crear nuevo usuario
                usuario = Usuarios(nombre=nombre_usuario, email=email)
                db.session.add(usuario)
                db.session.flush()  # Para obtener el ID
            
            # Buscar o crear programa
            programa = Programas.query.filter_by(nombre=nombre_programa).first()
            if not programa:
                # Crear nuevo programa
                programa = Programas(nombre=nombre_programa)
                db.session.add(programa)
                db.session.flush()  # Para obtener el ID
            
            # Verificar si ya existe un voluntariado para este usuario y programa
            voluntariado_existente = Voluntariados.query.filter_by(
                usuario_id=usuario.id, 
                programa_id=programa.id
            ).first()
            
            if voluntariado_existente:
                flash(f'{usuario.nombre} ya está registrado en el programa "{programa.nombre}"', 'warning')
                return redirect('/voluntariado')
            
            # Crear nuevo voluntariado
            nuevo_voluntariado = Voluntariados(
                rol=rol or None,
                usuario_id=usuario.id,
                programa_id=programa.id
            )
            
            db.session.add(nuevo_voluntariado)
            db.session.commit()
            
            mensaje_exito = f'¡{nombre_usuario} registrado exitosamente en "{nombre_programa}"!'
            if not usuario_existente:
                mensaje_exito += f' Usuario creado con email {email}.'
            if not Programas.query.filter_by(nombre=nombre_programa).first():
                mensaje_exito += f' Programa "{nombre_programa}" creado automáticamente.'
            
            flash(mensaje_exito, 'success')
            
        except Exception as e:
            db.session.rollback()
            flash(f'Error al registrar el voluntariado: {str(e)}', 'error')
        
        return redirect('/voluntariado')
    
    # Obtener todos los voluntariados para mostrar
    voluntariados_list = Voluntariados.query.order_by(Voluntariados.fecha_registro.desc()).all()
    programas_list = Programas.query.order_by(Programas.nombre).all()
    return render_template('voluntariado.html', voluntariados=voluntariados_list, programas=programas_list)




# Página de Administración - Ver todos los datos
@app.route('/admin')
def admin():
    # Verificar si el usuario está autenticado
    
    if not admin_required():
        flash('Debes iniciar sesión para acceder al panel de administración.', 'warning')
        return redirect('/login')
    
    # Obtener todos los datos de la base de datos
    usuarios = Usuario.query.all()
    programas = Programa.query.all()
    donaciones = Donacion.query.all()
    voluntariados = Voluntariado.query.all()
    
    # Estadísticas
    stats = {
        'total_usuarios': len(usuarios),
        'total_programas': len(programas),
        'total_donaciones': len(donaciones),
        'total_voluntariados': len(voluntariados)
    }
    
    return render_template('admin.html', 
                         usuarios=usuarios, 
                         programas=programas, 
                         donaciones=donaciones, 
                         voluntariados=voluntariados,
                         stats=stats)

# Página de Programas de Voluntariado
@app.route('/programas', methods=['GET', 'POST'])
def programas():
    if request.method == 'POST':
        nombre_org = request.form.get('nombre_org', '').strip()
        nombre_programa = request.form.get('nombre_programa', '').strip()
        descripcion = request.form.get('descripcion', '').strip()
        ubicacion = request.form.get('ubicacion', '').strip()
        fecha_evento = request.form.get('fecha_evento', '').strip()
        horario_evento = request.form.get('horario_evento', '').strip()
        limite_participantes = request.form.get('limite_participantes', 'no')
        num_participantes = request.form.get('num_participantes', '').strip() if limite_participantes == 'si' else None

        errores = []
        if not nombre_org:
            errores.append('El nombre de la organización/empresa es obligatorio.')
        if not nombre_programa:
            errores.append('El nombre del programa de voluntariado es obligatorio.')
        if not descripcion:
            errores.append('La descripción del voluntariado es obligatoria.')
        if not ubicacion:
            errores.append('La ubicación del evento es obligatoria.')
        if not fecha_evento:
            errores.append('La fecha del evento es obligatoria.')
        if not horario_evento:
            errores.append('El horario del evento es obligatorio.')
        if limite_participantes == 'si' and (not num_participantes or not num_participantes.isdigit() or int(num_participantes) <= 0):
            errores.append('Debes ingresar un número válido de participantes.')

        if errores:
            for error in errores:
                flash(error, 'error')
            return render_template('programas.html')

        # Guardar en la base de datos
        nuevo_programa = Programas(
            nombre=nombre_programa,
            descripcion=descripcion,
            organizacion=nombre_org,
            ubicacion=ubicacion,
            fecha_evento=fecha_evento,
            horario_evento=horario_evento,
            limite_participantes=(limite_participantes == 'si'),
            num_participantes=int(num_participantes) if limite_participantes == 'si' else None
        )
        db.session.add(nuevo_programa)
        db.session.commit()
        flash('¡Programa de voluntariado registrado exitosamente!', 'success')
        return render_template('programas.html')

    return render_template('programas.html')

# Servidor en marcha
if __name__ == '__main__':
    app.run(debug=True)