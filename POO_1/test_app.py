import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    from APP import app, db, Usuario, Programa
    print("✓ Importación exitosa")
    
    with app.app_context():
        db.create_all()
        print("✓ Base de datos creada")
        
        # Verificar tablas
        usuarios_count = Usuario.query.count()
        programas_count = Programa.query.count()
        
        print(f"✓ Usuarios en BD: {usuarios_count}")
        print(f"✓ Programas en BD: {programas_count}")
        
        if usuarios_count == 0:
            print("Agregando datos de ejemplo...")
            usuario = Usuario(nombre="Usuario de Prueba", email="test@email.com")
            programa = Programa(nombre="Programa de Prueba", descripcion="Programa de ejemplo")
            
            db.session.add(usuario)
            db.session.add(programa)
            db.session.commit()
            
            print("✓ Datos de ejemplo agregados")
        
        print("\n¡Todo funciona correctamente!")
        print("Para ejecutar la aplicación, usa: python APP.py")
        print("Luego visita: http://localhost:5000")
        
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
