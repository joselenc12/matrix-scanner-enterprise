#!/usr/bin/env python3
"""
🔮 Matrix Scanner Enterprise - Launcher Organizado
Desarrollado por JoseL Enc. JoseTusabe
Email: dev@soloylibre.com

Launcher principal para la versión organizada
"""

import sys
import os
from pathlib import Path

def print_banner():
    """Imprimir banner de Matrix Scanner"""
    print("🔮" + "="*70 + "🔮")
    print("🔮 MATRIX SCANNER ENTERPRISE - ORGANIZED VERSION 🔮")
    print("🔮" + "="*70 + "🔮")
    print("💻 Developed by JoseL Enc. JoseTusabe")
    print("📧 dev@soloylibre.com")
    print("🌐 JoseTusabe.com | SoloYLibre.com")
    print("📍 Bronx, NY - Roots: San José de Ocoa, Dominican Republic")
    print("🔮" + "="*70 + "🔮")
    print("")

def setup_paths():
    """Configurar paths para importaciones"""
    current_dir = Path(__file__).parent
    src_dir = current_dir / "src"
    
    print(f"📁 Current directory: {current_dir}")
    print(f"📁 Source directory: {src_dir}")
    
    # Agregar src al path
    if str(src_dir) not in sys.path:
        sys.path.insert(0, str(src_dir))
    
    return current_dir, src_dir

def test_imports():
    """Probar importaciones"""
    print("🔧 Testing imports...")
    
    try:
        from matrix_scanner.config.settings import MatrixConfig, get_config
        print("  ✅ Config module imported")
        
        from matrix_scanner.core.scanner import MatrixFileScanner
        print("  ✅ Scanner module imported")
        
        from matrix_scanner.core.comparator import MatrixComparator
        print("  ✅ Comparator module imported")
        
        from matrix_scanner.core.advanced_filters import MatrixAdvancedFilters
        print("  ✅ Advanced Filters module imported")
        
        from matrix_scanner.database.db_manager import MatrixDatabaseManager
        print("  ✅ Database module imported")
        
        from matrix_scanner.ui.matrix_interface import MatrixInterface
        print("  ✅ Interface module imported")
        
        from matrix_scanner.ui.preview_manager import MatrixPreviewManager
        print("  ✅ Preview Manager module imported")
        
        from matrix_scanner.utils.helpers import MatrixHelpers
        print("  ✅ Helpers module imported")
        
        from matrix_scanner.exporters.result_exporter import MatrixResultExporter
        print("  ✅ Exporter module imported")
        
        print("✅ All modules imported successfully!")
        return True
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

def run_application():
    """Ejecutar aplicación Matrix Scanner"""
    try:
        print("🚀 Starting Matrix Scanner Enterprise...")
        
        # Importar módulos necesarios
        from matrix_scanner.config.settings import get_config
        from matrix_scanner.ui.matrix_interface import MatrixInterface
        from matrix_scanner.database.db_manager import MatrixDatabaseManager
        from matrix_scanner.core.scanner import MatrixFileScanner
        from matrix_scanner.core.comparator import MatrixComparator
        
        # Cargar configuración
        print("⚙️ Loading configuration...")
        config = get_config()
        print("✅ Configuration loaded")
        
        # Inicializar componentes principales
        print("🔧 Initializing components...")
        
        # Base de datos
        db_manager = MatrixDatabaseManager(config)
        print("✅ Database manager initialized")
        
        # Scanner
        file_scanner = MatrixFileScanner(config)
        print("✅ File scanner initialized")
        
        # Comparador
        comparator = MatrixComparator(config)
        print("✅ Comparator initialized")
        
        # Interfaz
        interface = MatrixInterface(config)
        print("✅ Interface initialized")
        
        print("🟢 All components initialized successfully!")
        print("🚀 Launching Matrix Scanner Enterprise interface...")
        
        # Ejecutar interfaz
        interface.run()
        
    except Exception as e:
        print(f"❌ Error running Matrix Scanner Enterprise: {e}")
        import traceback
        traceback.print_exc()
        
        # Mostrar mensaje de error en GUI si es posible
        try:
            import tkinter as tk
            from tkinter import messagebox
            
            root = tk.Tk()
            root.withdraw()  # Ocultar ventana principal
            
            messagebox.showerror(
                "Matrix Scanner Enterprise Error",
                f"Error starting application:\n\n{str(e)}\n\nCheck console for details."
            )
            
        except:
            pass

def main():
    """Función principal"""
    print_banner()
    
    print("🔮 MATRIX SCANNER ENTERPRISE - ORGANIZED LAUNCHER")
    print("="*60)
    
    try:
        # Configurar paths
        current_dir, src_dir = setup_paths()
        
        # Verificar estructura
        if not src_dir.exists():
            print(f"❌ Source directory not found: {src_dir}")
            print("Please ensure you're running from the correct directory.")
            input("Press Enter to exit...")
            return
        
        # Probar importaciones
        if not test_imports():
            print("❌ Import test failed. Cannot continue.")
            input("Press Enter to exit...")
            return
        
        print("\n🟢 MATRIX SCANNER ENTERPRISE READY!")
        print("="*50)
        
        # Ejecutar aplicación
        run_application()
        
    except KeyboardInterrupt:
        print("\n🔮 Matrix Scanner Enterprise interrupted by user")
    except Exception as e:
        print(f"❌ Critical error: {e}")
        import traceback
        traceback.print_exc()
    finally:
        print("\n🔮 Matrix Scanner Enterprise session terminated")
        print("💻 Thank you for using Matrix Scanner Enterprise by JoseTusabe")
        print("📧 For support: dev@soloylibre.com")
        print("🔮" + "="*70 + "🔮")

if __name__ == "__main__":
    main()
