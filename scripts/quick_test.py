#!/usr/bin/env python3
"""
🔮 Matrix Scanner Enterprise - Quick Test
Desarrollado por JoseL Enc. JoseTusabe
Email: dev@soloylibre.com

Script de prueba rápida para verificar que todo funciona
"""

import sys
import os
from pathlib import Path

# Agregar src al path
sys.path.insert(0, str(Path(__file__).parent / "src"))

def test_imports():
    """Test de importaciones"""
    print("🔮 MATRIX SCANNER ENTERPRISE - QUICK TEST")
    print("=" * 60)
    print("📦 Testing imports...")
    
    test_results = {}
    
    # Test imports básicos
    basic_modules = {
        'tkinter': 'GUI framework',
        'sqlite3': 'Database',
        'threading': 'Threading',
        'json': 'JSON handling',
        'pathlib': 'Path handling'
    }
    
    for module, description in basic_modules.items():
        try:
            __import__(module)
            test_results[module] = True
            print(f"✅ {module:<12} - {description}")
        except ImportError:
            test_results[module] = False
            print(f"❌ {module:<12} - {description} [MISSING]")
    
    # Test imports opcionales
    optional_modules = {
        'PIL': 'Image processing (Pillow)',
        'psutil': 'System monitoring',
        'tqdm': 'Progress bars'
    }
    
    print("\n📦 Testing optional dependencies...")
    for module, description in optional_modules.items():
        try:
            __import__(module)
            test_results[module] = True
            print(f"✅ {module:<12} - {description}")
        except ImportError:
            test_results[module] = False
            print(f"⚠️ {module:<12} - {description} [OPTIONAL - MISSING]")
    
    # Test imports de la aplicación
    print("\n📦 Testing Matrix Scanner modules...")
    app_modules = [
        ('config.settings', 'Configuration'),
        ('core.scanner', 'File Scanner'),
        ('core.comparator', 'Comparator'),
        ('database.db_manager', 'Database Manager'),
        ('ui.matrix_interface', 'Matrix Interface'),
        ('utils.helpers', 'Helper Utilities'),
        ('exporters.result_exporter', 'Result Exporter')
    ]
    
    for module_name, description in app_modules:
        try:
            __import__(module_name)
            test_results[module_name] = True
            print(f"✅ {module_name:<25} - {description}")
        except ImportError as e:
            test_results[module_name] = False
            print(f"❌ {module_name:<25} - {description} [ERROR: {str(e)[:50]}]")
    
    return test_results

def test_basic_functionality():
    """Test de funcionalidad básica"""
    print("\n🔧 Testing basic functionality...")
    
    try:
        # Test configuración
        from config.settings import get_config
        config = get_config()
        print(f"✅ Configuration loaded: {config.config_path}")
        
        # Test base de datos
        from database.db_manager import MatrixDatabaseManager
        db_manager = MatrixDatabaseManager(config)
        stats = db_manager.get_database_stats()
        print(f"✅ Database initialized: {len(stats)} stats")
        
        # Test scanner
        from core.scanner import MatrixFileScanner
        scanner = MatrixFileScanner(config)
        print(f"✅ Scanner initialized")
        
        # Test comparador
        from core.comparator import MatrixComparator
        comparator = MatrixComparator(config)
        print(f"✅ Comparator initialized")
        
        # Test helpers
        from utils.helpers import MatrixHelpers
        formatted = MatrixHelpers.format_bytes(1234567)
        print(f"✅ Helpers working: {formatted}")
        
        # Test exportador
        from exporters.result_exporter import MatrixResultExporter
        exporter = MatrixResultExporter(config)
        print(f"✅ Exporter initialized")
        
        return True
        
    except Exception as e:
        print(f"❌ Functionality test failed: {e}")
        return False

def test_interface_creation():
    """Test de creación de interfaz (sin mostrar)"""
    print("\n🎨 Testing interface creation...")
    
    try:
        from config.settings import get_config
        from ui.matrix_interface import MatrixInterface
        
        config = get_config()
        
        # Crear interfaz sin mostrar
        interface = MatrixInterface(config)
        print("✅ Matrix Interface created successfully")
        
        # Test variables
        interface.dir_a.set("/test/path/a")
        interface.dir_b.set("/test/path/b")
        print("✅ Interface variables working")
        
        # Destruir interfaz
        interface.root.destroy()
        print("✅ Interface destroyed cleanly")
        
        return True
        
    except Exception as e:
        print(f"❌ Interface test failed: {e}")
        return False

def main():
    """Función principal de test"""
    print("🚀 Starting Matrix Scanner Enterprise Quick Test...\n")
    
    # Test 1: Imports
    import_results = test_imports()
    
    # Test 2: Funcionalidad básica
    functionality_ok = test_basic_functionality()
    
    # Test 3: Interfaz
    interface_ok = test_interface_creation()
    
    # Resumen
    print("\n" + "=" * 60)
    print("📊 QUICK TEST SUMMARY")
    print("=" * 60)
    
    # Contar imports exitosos
    basic_imports = ['tkinter', 'sqlite3', 'threading', 'json', 'pathlib']
    app_imports = [name for name, _ in [
        ('config.settings', ''),
        ('core.scanner', ''),
        ('core.comparator', ''),
        ('database.db_manager', ''),
        ('ui.matrix_interface', ''),
        ('utils.helpers', ''),
        ('exporters.result_exporter', '')
    ]]
    
    basic_passed = sum(1 for module in basic_imports if import_results.get(module, False))
    app_passed = sum(1 for module in app_imports if import_results.get(module, False))
    
    print(f"📦 Basic imports: {basic_passed}/{len(basic_imports)} passed")
    print(f"🔮 App modules: {app_passed}/{len(app_imports)} passed")
    print(f"🔧 Functionality: {'✅ PASS' if functionality_ok else '❌ FAIL'}")
    print(f"🎨 Interface: {'✅ PASS' if interface_ok else '❌ FAIL'}")
    
    # Evaluación general
    total_score = basic_passed + app_passed + (1 if functionality_ok else 0) + (1 if interface_ok else 0)
    max_score = len(basic_imports) + len(app_imports) + 2
    
    percentage = (total_score / max_score) * 100
    
    print(f"\n🎯 Overall Score: {total_score}/{max_score} ({percentage:.1f}%)")
    
    if percentage >= 90:
        print("🟢 EXCELLENT - Matrix Scanner Enterprise is ready!")
        print("🚀 You can run main.py or the Jupyter notebook")
    elif percentage >= 70:
        print("🟡 GOOD - Minor issues detected, but should work")
        print("⚠️ Check missing dependencies above")
    else:
        print("🔴 ISSUES DETECTED - Multiple components failed")
        print("🔧 Please fix the errors above before running")
    
    print("\n💻 Developed by JoseL Enc. JoseTusabe")
    print("📧 dev@soloylibre.com")
    print("🌐 JoseTusabe.com | SoloYLibre.com")
    print("=" * 60)

if __name__ == "__main__":
    main()
