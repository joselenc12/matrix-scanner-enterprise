#!/usr/bin/env python3
"""
🔮 Matrix Scanner Enterprise - Test Organizado
Prueba rápida de la versión organizada
"""

import sys
from pathlib import Path

def test_organized_version():
    """Probar versión organizada"""
    print("🔮 TESTING MATRIX SCANNER ENTERPRISE - ORGANIZED VERSION")
    print("="*60)
    
    # Configurar paths
    current_dir = Path(__file__).parent
    src_dir = current_dir / "src"
    
    print(f"📁 Current directory: {current_dir}")
    print(f"📁 Source directory: {src_dir}")
    
    if str(src_dir) not in sys.path:
        sys.path.insert(0, str(src_dir))
    
    # Probar importaciones básicas
    print("\n🔧 Testing basic imports...")
    
    try:
        import tkinter as tk
        print("  ✅ tkinter - GUI framework")
    except ImportError:
        print("  ❌ tkinter - GUI framework")
        return False
    
    try:
        import sqlite3
        print("  ✅ sqlite3 - Database")
    except ImportError:
        print("  ❌ sqlite3 - Database")
        return False
    
    # Probar importaciones de Matrix Scanner
    print("\n🔧 Testing Matrix Scanner modules...")
    
    try:
        from matrix_scanner.config.settings import MatrixConfig, get_config
        print("  ✅ Config module")
        
        # Probar configuración
        config = get_config()
        print(f"  ✅ Configuration loaded: {config.config_file}")
        
    except Exception as e:
        print(f"  ❌ Config module: {e}")
        return False
    
    try:
        from matrix_scanner.core.scanner import MatrixFileScanner
        print("  ✅ Scanner module")
        
        # Probar scanner
        scanner = MatrixFileScanner(config)
        print("  ✅ Scanner initialized")
        
    except Exception as e:
        print(f"  ❌ Scanner module: {e}")
        return False
    
    try:
        from matrix_scanner.core.comparator import MatrixComparator
        print("  ✅ Comparator module")
        
        # Probar comparador
        comparator = MatrixComparator(config)
        print("  ✅ Comparator initialized")
        
    except Exception as e:
        print(f"  ❌ Comparator module: {e}")
        return False
    
    try:
        from matrix_scanner.database.db_manager import MatrixDatabaseManager
        print("  ✅ Database module")
        
        # Probar base de datos
        db_manager = MatrixDatabaseManager(config)
        print("  ✅ Database initialized")
        
    except Exception as e:
        print(f"  ❌ Database module: {e}")
        return False
    
    try:
        from matrix_scanner.ui.matrix_interface import MatrixInterface
        print("  ✅ Interface module")
        
        # Probar interfaz (sin mostrar)
        interface = MatrixInterface(config)
        print("  ✅ Interface initialized")
        
        # Destruir interfaz inmediatamente
        if hasattr(interface, 'root') and interface.root:
            interface.root.destroy()
        
    except Exception as e:
        print(f"  ❌ Interface module: {e}")
        return False
    
    print("\n🟢 ALL TESTS PASSED!")
    print("✅ Matrix Scanner Enterprise - Organized Version is working!")
    
    return True

def main():
    """Función principal"""
    try:
        success = test_organized_version()
        
        if success:
            print("\n🚀 READY TO RUN!")
            print("Execute: python run_matrix_scanner.py")
        else:
            print("\n❌ TESTS FAILED!")
            print("Please check the error messages above.")
        
        print("\n💻 Developed by JoseL Enc. JoseTusabe")
        print("📧 dev@soloylibre.com")
        print("🔮" + "="*60 + "🔮")
        
    except Exception as e:
        print(f"❌ Critical error during testing: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
