#!/usr/bin/env python3
"""
Script para probar las validaciones del sistema
"""

import sys
import os

# Agregar el directorio actual al path para las importaciones
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from APP import (app, validar_email, validar_longitud_texto, 
                     validar_numero_positivo, validar_nombre_persona,
                     validar_datos_donacion, validar_datos_voluntariado)
    
    def probar_validaciones():
        print("="*60)
        print("🧪 PRUEBAS DE VALIDACIONES")
        print("="*60)
        
        # Probar validación de email
        print("\n📧 Pruebas de Email:")
        emails_prueba = [
            "usuario@ejemplo.com",    # Válido
            "test@test.co",           # Válido
            "invalido@",              # Inválido
            "sin-arroba.com",         # Inválido
            "",                       # Válido (opcional)
            "muy-largo@" + "a"*100 + ".com"  # Muy largo
        ]
        
        for email in emails_prueba:
            resultado = validar_email(email)
            print(f"   {email:<30} -> {'✅ Válido' if resultado else '❌ Inválido'}")
        
        # Probar validación de nombres
        print("\n👤 Pruebas de Nombres:")
        nombres_prueba = [
            "Juan Pérez",             # Válido
            "María José García-López", # Válido
            "A",                      # Muy corto
            "x" * 90,                 # Muy largo
            "Juan123",                # Con números
            "",                       # Vacío
        ]
        
        for nombre in nombres_prueba:
            valido, mensaje = validar_nombre_persona(nombre)
            print(f"   {nombre:<30} -> {'✅' if valido else '❌'} {mensaje if not valido else 'Válido'}")
        
        # Probar validación de números
        print("\n🔢 Pruebas de Números:")
        numeros_prueba = ["5", "0", "-1", "1000000", "abc", ""]
        
        for numero in numeros_prueba:
            valido, mensaje = validar_numero_positivo(numero)
            print(f"   {numero:<10} -> {'✅' if valido else '❌'} {mensaje if not valido else 'Válido'}")
        
        # Probar validación de donaciones
        print("\n💝 Pruebas de Donaciones:")
        donaciones_prueba = [
            {
                "categoria": "Ropa",
                "descripcion": "Ropa en buen estado",
                "cantidad": "5",
                "nom_usuario": "Juan Pérez"
            },  # Válida
            {
                "categoria": "",
                "descripcion": "Sin categoría"
            },  # Inválida - sin categoría
            {
                "categoria": "Comida",
                "cantidad": "-5"
            },  # Inválida - cantidad negativa
        ]
        
        for i, donacion in enumerate(donaciones_prueba, 1):
            errores = validar_datos_donacion(donacion)
            print(f"   Donación {i}: {'✅ Válida' if not errores else '❌ Errores:'}")
            for error in errores:
                print(f"      - {error}")
        
        # Probar validación de voluntariados
        print("\n🤝 Pruebas de Voluntariados:")
        voluntariados_prueba = [
            {
                "nom_usuario": "Ana López",
                "correo": "ana@email.com",
                "nom_programas": "Ayuda Social",
                "rol": "Coordinadora"
            },  # Válido
            {
                "nom_usuario": "",
                "correo": "invalido",
                "nom_programas": "X"
            },  # Inválido - múltiples errores
        ]
        
        for i, voluntariado in enumerate(voluntariados_prueba, 1):
            errores = validar_datos_voluntariado(voluntariado)
            print(f"   Voluntariado {i}: {'✅ Válido' if not errores else '❌ Errores:'}")
            for error in errores:
                print(f"      - {error}")
        
        print("\n" + "="*60)
        print("✅ Pruebas de validaciones completadas")
        print("="*60)

    if __name__ == "__main__":
        print("Sistema de Donaciones y Voluntariado")
        print("Pruebas de Validaciones")
        print("-" * 40)
        
        probar_validaciones()
        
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
