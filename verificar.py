#!/usr/bin/env python3
"""
Script de prueba para el Juego de Memoria v2.0
Verifica que todas las dependencias y funciones están correctas
"""

import sys
import os

def verificar_dependencias():
    """Verifica que pygame está instalado"""
    print("🔍 Verificando dependencias...")
    try:
        import pygame
        print(f"✅ Pygame {pygame.version.ver} instalado correctamente")
        return True
    except ImportError:
        print("❌ Pygame no está instalado")
        print("   Instálalo con: pip install pygame")
        return False

def verificar_archivos():
    """Verifica que los archivos necesarios existen"""
    print("\n🔍 Verificando archivos...")
    
    archivos_necesarios = [
        "juego_memoria_v2.py",
        "rankings.json",
        "config.ini"
    ]
    
    ruta_actual = os.path.dirname(os.path.abspath(__file__))
    todos_ok = True
    
    for archivo in archivos_necesarios:
        ruta = os.path.join(ruta_actual, archivo)
        if os.path.exists(ruta):
            print(f"✅ {archivo}")
        else:
            print(f"⚠️  {archivo} (puede no existir aún)")
    
    return todos_ok

def verificar_python():
    """Verifica versión de Python"""
    print("\n🔍 Verificando Python...")
    version = sys.version_info
    print(f"✅ Python {version.major}.{version.minor}.{version.micro}")
    
    if version.major >= 3 and version.minor >= 8:
        print("✅ Versión compatible")
        return True
    else:
        print("❌ Se requiere Python 3.8+")
        return False

def verificar_codigo():
    """Verifica la sintaxis del código principal"""
    print("\n🔍 Verificando sintaxis del código...")
    
    try:
        import ast
        with open("juego_memoria_v2.py", 'r', encoding='utf-8') as f:
            codigo = f.read()
        ast.parse(codigo)
        print("✅ Sintaxis válida")
        return True
    except SyntaxError as e:
        print(f"❌ Error de sintaxis: {e}")
        return False
    except FileNotFoundError:
        print("❌ No se encontró juego_memoria_v2.py")
        return False

def main():
    """Ejecuta todas las verificaciones"""
    print("=" * 50)
    print("🎮 VERIFICADOR DEL JUEGO DE MEMORIA v2.0")
    print("=" * 50)
    
    checks = [
        verificar_python(),
        verificar_dependencias(),
        verificar_archivos(),
        verificar_codigo(),
    ]
    
    print("\n" + "=" * 50)
    if all(checks):
        print("✅ ¡TODAS LAS VERIFICACIONES PASARON!")
        print("\nPara ejecutar el juego, usa:")
        print("  python juego_memoria_v2.py")
        return 0
    else:
        print("❌ Hay problemas que necesitan solución")
        print("\nIntenta:")
        print("  1. pip install pygame")
        print("  2. Usar Python 3.8+")
        return 1

if __name__ == "__main__":
    sys.exit(main())
