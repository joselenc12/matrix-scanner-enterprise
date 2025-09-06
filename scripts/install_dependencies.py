#!/usr/bin/env python3
"""
🔮 Matrix Scanner Enterprise - Dependency Installer
Desarrollado por JoseL Enc. JoseTusabe
Email: dev@soloylibre.com

Instalador automático de dependencias con detección inteligente
"""

import sys
import subprocess
import importlib
from pathlib import Path

def print_banner():
    """Imprimir banner de instalación"""
    print("🔮" + "="*70 + "🔮")
    print("🔮 MATRIX SCANNER ENTERPRISE - DEPENDENCY INSTALLER 🔮")
    print("🔮" + "="*70 + "🔮")
    print("💻 Developed by JoseL Enc. JoseTusabe")
    print("📧 dev@soloylibre.com")
    print("🔮" + "="*70 + "🔮")
    print("")

def check_python_version():
    """Verificar versión de Python"""
    print("🐍 Checking Python version...")
    if sys.version_info < (3, 8):
        print(f"❌ Python 3.8+ required. Current: {sys.version}")
        return False
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro} - OK")
    return True

def check_package(package_name, import_name=None):
    """Verificar si un paquete está instalado"""
    if import_name is None:
        import_name = package_name
    
    try:
        importlib.import_module(import_name)
        return True
    except ImportError:
        return False

def install_package(package_name, description=""):
    """Instalar un paquete"""
    try:
        print(f"📦 Installing {package_name}...")
        result = subprocess.run([
            sys.executable, "-m", "pip", "install", package_name
        ], capture_output=True, text=True, timeout=300)
        
        if result.returncode == 0:
            print(f"✅ {package_name} installed successfully")
            return True
        else:
            print(f"❌ {package_name} installation failed: {result.stderr[:100]}")
            return False
            
    except subprocess.TimeoutExpired:
        print(f"⏰ {package_name} installation timed out")
        return False
    except Exception as e:
        print(f"❌ Error installing {package_name}: {e}")
        return False

def main():
    """Función principal de instalación"""
    print_banner()
    
    # Verificar Python
    if not check_python_version():
        input("Press Enter to exit...")
        return
    
    print("\n📋 DEPENDENCY CHECK AND INSTALLATION")
    print("="*50)
    
    # Dependencias principales
    core_dependencies = [
        ("Pillow", "PIL", "Advanced image processing and previews"),
        ("psutil", "psutil", "System and process monitoring"),
        ("tqdm", "tqdm", "Progress bars and monitoring")
    ]
    
    # Dependencias opcionales para características avanzadas
    optional_dependencies = [
        ("opencv-python", "cv2", "Video preview and frame extraction"),
        ("matplotlib", "matplotlib", "Statistical charts and visualizations"),
        ("numpy", "numpy", "High-performance numerical computations"),
        ("pandas", "pandas", "Data analysis and manipulation")
    ]
    
    # Verificar e instalar dependencias principales
    print("\n🔧 CORE DEPENDENCIES:")
    core_missing = []
    
    for package, import_name, description in core_dependencies:
        if check_package(package, import_name):
            print(f"✅ {package:<15} - {description}")
        else:
            print(f"❌ {package:<15} - {description} [MISSING]")
            core_missing.append((package, import_name, description))
    
    # Instalar dependencias principales faltantes
    if core_missing:
        print(f"\n📦 Installing {len(core_missing)} core dependencies...")
        for package, import_name, description in core_missing:
            install_package(package, description)
    
    # Verificar dependencias opcionales
    print("\n🔧 OPTIONAL DEPENDENCIES (for enhanced features):")
    optional_missing = []
    
    for package, import_name, description in optional_dependencies:
        if check_package(package, import_name):
            print(f"✅ {package:<15} - {description}")
        else:
            print(f"⚠️ {package:<15} - {description} [OPTIONAL - MISSING]")
            optional_missing.append((package, import_name, description))
    
    # Preguntar sobre dependencias opcionales
    if optional_missing:
        print(f"\n🤔 Found {len(optional_missing)} optional dependencies missing.")
        print("These enable advanced features like video preview and statistical analysis.")
        
        response = input("Install optional dependencies? (y/N): ").lower().strip()
        
        if response == 'y':
            print(f"\n📦 Installing {len(optional_missing)} optional dependencies...")
            for package, import_name, description in optional_missing:
                install_package(package, description)
        else:
            print("⚠️ Skipping optional dependencies. Some features may be limited.")
    
    # Verificación final
    print("\n🔍 FINAL VERIFICATION:")
    print("="*30)
    
    all_dependencies = core_dependencies + optional_dependencies
    installed_count = 0
    
    for package, import_name, description in all_dependencies:
        if check_package(package, import_name):
            print(f"✅ {package}")
            installed_count += 1
        else:
            print(f"❌ {package}")
    
    # Resumen
    total_deps = len(all_dependencies)
    core_deps = len(core_dependencies)
    
    print(f"\n📊 INSTALLATION SUMMARY:")
    print(f"   Total dependencies: {installed_count}/{total_deps}")
    print(f"   Core dependencies: {min(installed_count, core_deps)}/{core_deps}")
    print(f"   Optional dependencies: {max(0, installed_count - core_deps)}/{total_deps - core_deps}")
    
    # Verificar dependencias críticas
    critical_missing = []
    for package, import_name, description in core_dependencies:
        if not check_package(package, import_name):
            critical_missing.append(package)
    
    if critical_missing:
        print(f"\n⚠️ WARNING: {len(critical_missing)} critical dependencies missing:")
        for package in critical_missing:
            print(f"   • {package}")
        print("\nMatrix Scanner Enterprise may not work properly without these.")
    else:
        print(f"\n🟢 ALL CORE DEPENDENCIES INSTALLED!")
        print("Matrix Scanner Enterprise is ready to run.")
    
    # Instrucciones finales
    print(f"\n🚀 NEXT STEPS:")
    print("1. Run Matrix Scanner Enterprise:")
    print("   python MATRIX_WORKING.py")
    print("")
    print("2. Or use the guaranteed launcher:")
    print("   python LAUNCH_MATRIX_SCANNER.py")
    print("")
    print("3. For testing:")
    print("   python quick_test.py")
    print("")
    
    print("💻 Developed by JoseL Enc. JoseTusabe")
    print("📧 dev@soloylibre.com")
    print("🔮" + "="*70 + "🔮")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n🔮 Installation interrupted by user")
    except Exception as e:
        print(f"\n❌ Critical installation error: {e}")
        import traceback
        traceback.print_exc()
    finally:
        input("\nPress Enter to exit...")
