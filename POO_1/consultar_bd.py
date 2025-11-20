#!/usr/bin/env python3


import sys
import os
from datetime import datetime

# Agregar el directorio actual al path para las importaciones
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from APP import app, db, Usuario, Programa, Donacion, Voluntariado
    
    def mostrar_datos():
        print("="*60)
        print("🗄️  CONSULTA DE BASE DE DATOS")
        print("="*60)
        
        with app.app_context():
            # Obtener todos los datos
            usuarios = Usuario.query.all()
            programas = Programa.query.all()
            donaciones = Donacion.query.all()
            voluntariados = Voluntariado.query.all()
            
            # Mostrar estadísticas
            print(f"\n📊 ESTADÍSTICAS GENERALES")
            print("-" * 30)
            print(f"👥 Usuarios registrados: {len(usuarios)}")
            print(f"📋 Programas activos: {len(programas)}")
            print(f"💝 Donaciones realizadas: {len(donaciones)}")
            print(f"🤝 Voluntariados activos: {len(voluntariados)}")
            
            # Mostrar usuarios
            print(f"\n👥 USUARIOS REGISTRADOS ({len(usuarios)})")
            print("-" * 50)
            if usuarios:
                for usuario in usuarios:
                    print(f"ID: {usuario.id}")
                    print(f"   Nombre: {usuario.nombre}")
                    print(f"   Email: {usuario.email or 'No especificado'}")
                    print(f"   Registro: {usuario.fecha_registro.strftime('%d/%m/%Y %H:%M')}")
                    print(f"   Donaciones: {len(usuario.donaciones)}")
                    print(f"   Voluntariados: {len(usuario.voluntariados)}")
                    print()
            else:
                print("   No hay usuarios registrados")
            
            # Mostrar programas
            print(f"\n📋 PROGRAMAS DE VOLUNTARIADO ({len(programas)})")
            print("-" * 50)
            if programas:
                for programa in programas:
                    print(f"ID: {programa.id}")
                    print(f"   Nombre: {programa.nombre}")
                    print(f"   Descripción: {programa.descripcion or 'Sin descripción'}")
                    print(f"   Voluntarios: {len(programa.voluntariados)}")
                    print()
            else:
                print("   No hay programas registrados")
            
            # Mostrar donaciones
            print(f"\n💝 DONACIONES REGISTRADAS ({len(donaciones)})")
            print("-" * 50)
            if donaciones:
                for donacion in donaciones:
                    print(f"ID: {donacion.id}")
                    print(f"   Categoría: {donacion.categoria}")
                    print(f"   Descripción: {donacion.descripcion or 'Sin descripción'}")
                    print(f"   Marca: {donacion.marca or 'No especificada'}")
                    if donacion.cantidad:
                        print(f"   Cantidad: {donacion.cantidad} {donacion.unidad_medicion or ''}")
                    print(f"   Donante: {donacion.usuario.nombre if donacion.usuario else 'Anónimo'}")
                    print(f"   Fecha: {donacion.fecha_donacion.strftime('%d/%m/%Y %H:%M')}")
                    print()
            else:
                print("   No hay donaciones registradas")
            
            # Mostrar voluntariados
            print(f"\n🤝 VOLUNTARIADOS ACTIVOS ({len(voluntariados)})")
            print("-" * 50)
            if voluntariados:
                for voluntariado in voluntariados:
                    print(f"ID: {voluntariado.id}")
                    print(f"   Voluntario: {voluntariado.usuario.nombre}")
                    print(f"   Email: {voluntariado.usuario.email or 'No especificado'}")
                    print(f"   Programa: {voluntariado.programa.nombre}")
                    print(f"   Rol: {voluntariado.rol or 'No especificado'}")
                    print(f"   Fecha: {voluntariado.fecha_registro.strftime('%d/%m/%Y %H:%M')}")
                    print()
            else:
                print("   No hay voluntariados registrados")
            
            print("="*60)
            print("✅ Consulta completada exitosamente")
            print("="*60)

    def buscar_por_nombre(nombre):
        print(f"\n🔍 BÚSQUEDA POR NOMBRE: '{nombre}'")
        print("-" * 40)
        
        with app.app_context():
            # Buscar usuarios
            usuarios = Usuario.query.filter(Usuario.nombre.contains(nombre)).all()
            if usuarios:
                print(f"👥 Usuarios encontrados: {len(usuarios)}")
                for usuario in usuarios:
                    print(f"   - {usuario.nombre} ({usuario.email or 'sin email'})")
            else:
                print("   No se encontraron usuarios")

    if __name__ == "__main__":
        print("Sistema de Donaciones y Voluntariado")
        print("Consulta de Base de Datos")
        
        if len(sys.argv) > 1:
            if sys.argv[1] == "--buscar" and len(sys.argv) > 2:
                buscar_por_nombre(sys.argv[2])
            else:
                print("Uso: python consultar_bd.py [--buscar nombre]")
        else:
            mostrar_datos()
            
except ImportError as e:
    print(f"❌ Error de importación: {e}")
    print("\nAsegúrate de que:")
    print("1. El archivo APP.py existe en el mismo directorio")
    print("2. Flask y Flask-SQLAlchemy están instalados")
    print("3. El entorno virtual está activado")
    sys.exit(1)
except Exception as e:
    print(f"❌ Error inesperado: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
