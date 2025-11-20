#!/usr/bin/env python3
"""
Script para inicializar la base de datos con datos de ejemplo
"""

import sys
import os

# Agregar el directorio actual al path para las importaciones
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from APP import app, db, Usuario, Programa, Donacion, Voluntariado
    from datetime import datetime
    from werkzeug.security import generate_password_hash

    def init_database():
        print("Inicializando base de datos...")

        with app.app_context():
            try:
                # Crear todas las tablas si no existen
                db.create_all()
                print("✓ Tablas creadas/verificadas correctamente")

                # Verificar si ya hay datos
                usuarios_existentes = Usuario.query.count()
                programas_existentes = Programa.query.count()

                print(f"✓ Usuarios existentes: {usuarios_existentes}")
                print(f"✓ Programas existentes: {programas_existentes}")

                if usuarios_existentes == 0:
                    print("Agregando usuarios de ejemplo...")

                    usuario1 = Usuario(
                        nombre="María García",
                        alias="maria_garcia",
                        edad=30,
                        genero="Femenino",
                        nacionalidad="Mexicana",
                        cp="76000",
                        colonia="Centro",
                        calle="Av. Reforma",
                        num_int="1",
                        num_ext="100",
                        estado="Querétaro",
                        pais="México",
                        email="maria@email.com",
                        password_hash=generate_password_hash("maria123"),
                        is_admin=False
                    )

                    usuario2 = Usuario(
                        nombre="Juan Pérez",
                        alias="juan_perez",
                        edad=35,
                        genero="Masculino",
                        nacionalidad="Mexicana",
                        cp="76010",
                        colonia="San Pablo",
                        calle="Calle 5",
                        num_int="2",
                        num_ext="101",
                        estado="Querétaro",
                        pais="México",
                        email="juan@email.com",
                        password_hash=generate_password_hash("juan123"),
                        is_admin=False
                    )

                    db.session.add_all([usuario1, usuario2])
                    print("✓ Usuarios de ejemplo agregados")

                if programas_existentes == 0:
                    print("Agregando programas de ejemplo...")

                    programa1 = Programa(
                        nombre="Ayuda Alimentaria",
                        descripcion="Distribución de alimentos a familias necesitadas"
                    )
                    programa2 = Programa(
                        nombre="Educación Comunitaria",
                        descripcion="Enseñanza y apoyo escolar para niños"
                    )
                    programa3 = Programa(
                        nombre="Medio Ambiente",
                        descripcion="Actividades de conservación y limpieza"
                    )
                    programa4 = Programa(
                        nombre="Salud Comunitaria",
                        descripcion="Brigadas de salud y primeros auxilios"
                    )

                    db.session.add_all([programa1, programa2, programa3, programa4])
                    print("✓ Programas de ejemplo agregados")

                # Confirmar todos los cambios
                db.session.commit()

                # Mostrar estadísticas finales
                total_usuarios = Usuario.query.count()
                total_programas = Programa.query.count()
                total_donaciones = Donacion.query.count()
                total_voluntariados = Voluntariado.query.count()

                print("\n" + "="*50)
                print("ESTADÍSTICAS DE LA BASE DE DATOS")
                print("="*50)
                print(f"Usuarios registrados: {total_usuarios}")
                print(f"Programas disponibles: {total_programas}")
                print(f"Donaciones registradas: {total_donaciones}")
                print(f"Voluntariados activos: {total_voluntariados}")
                print("="*50)
                print("\n✓ Base de datos inicializada correctamente")
                print("\nPuedes ejecutar la aplicación con:")
                print("  python APP.py")
                print("\nO usar el archivo:")
                print("  run_app.bat")

            except Exception as e:
                print(f"❌ Error al inicializar la base de datos: {e}")
                import traceback
                traceback.print_exc()
                return False

        return True

    if __name__ == "__main__":
        print("Sistema de Donaciones y Voluntariado")
        print("Inicializador de Base de Datos")
        print("-" * 40)

        if init_database():
            print("\n¡Inicialización completada exitosamente!")
        else:
            print("\n❌ Error durante la inicialización")
            sys.exit(1)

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