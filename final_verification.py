#!/usr/bin/env python3
"""
🔮 Matrix Scanner Enterprise - Final Verification
Desarrollado por JoseL Enc. JoseTusabe
Email: dev@soloylibre.com

Verificación final del proyecto organizado
"""

import sys
import os
from pathlib import Path

def print_banner():
    """Imprimir banner de verificación"""
    print("🔮" + "="*70 + "🔮")
    print("🔮 MATRIX SCANNER ENTERPRISE - FINAL VERIFICATION 🔮")
    print("🔮" + "="*70 + "🔮")
    print("💻 Developed by JoseL Enc. JoseTusabe")
    print("📧 dev@soloylibre.com")
    print("🌐 JoseTusabe.com | SoloYLibre.com")
    print("📍 Bronx, NY - Roots: San José de Ocoa, Dominican Republic")
    print("🔮" + "="*70 + "🔮")
    print("")

def verify_structure():
    """Verificar estructura del proyecto"""
    print("🏗️ VERIFYING PROJECT STRUCTURE")
    print("="*40)
    
    current_dir = Path(__file__).parent
    
    # Estructura esperada
    expected_structure = {
        'src/matrix_scanner': ['config', 'core', 'database', 'ui', 'utils', 'exporters'],
        'docs': ['USER_GUIDE.md', 'CHANGELOG.md', 'QUICK_START.md'],
        'scripts': ['install_dependencies.py', 'quick_test.py', 'prepare_for_github.py'],
        'config': ['matrix_config.json'],
        'data': ['exports', 'logs', 'cache'],
        'tests': ['__init__.py']
    }
    
    # Archivos principales esperados
    expected_files = [
        'matrix_scanner.py',
        'run_matrix_scanner.py',
        'setup.py',
        'requirements.txt',
        'LICENSE',
        'README.md',
        '.gitignore'
    ]
    
    structure_ok = True
    
    # Verificar directorios
    for base_dir, subdirs in expected_structure.items():
        base_path = current_dir / base_dir
        if base_path.exists():
            print(f"✅ {base_dir}/")
            for subdir in subdirs:
                sub_path = base_path / subdir
                if sub_path.exists():
                    print(f"  ✅ {subdir}")
                else:
                    print(f"  ❌ {subdir} - MISSING")
                    structure_ok = False
        else:
            print(f"❌ {base_dir}/ - MISSING")
            structure_ok = False
    
    # Verificar archivos principales
    print(f"\n📄 Main Files:")
    for file_name in expected_files:
        file_path = current_dir / file_name
        if file_path.exists():
            print(f"✅ {file_name}")
        else:
            print(f"❌ {file_name} - MISSING")
            structure_ok = False
    
    return structure_ok

def verify_imports():
    """Verificar importaciones"""
    print("\n🔧 VERIFYING IMPORTS")
    print("="*30)
    
    # Configurar paths
    current_dir = Path(__file__).parent
    src_dir = current_dir / "src"
    
    if str(src_dir) not in sys.path:
        sys.path.insert(0, str(src_dir))
    
    imports_ok = True
    
    # Lista de módulos a verificar
    modules_to_test = [
        ('matrix_scanner.config.settings', 'MatrixConfig, get_config'),
        ('matrix_scanner.core.scanner', 'MatrixFileScanner'),
        ('matrix_scanner.core.comparator', 'MatrixComparator'),
        ('matrix_scanner.core.advanced_filters', 'MatrixAdvancedFilters'),
        ('matrix_scanner.database.db_manager', 'MatrixDatabaseManager'),
        ('matrix_scanner.ui.matrix_interface', 'MatrixInterface'),
        ('matrix_scanner.ui.preview_manager', 'MatrixPreviewManager'),
        ('matrix_scanner.utils.helpers', 'MatrixHelpers'),
        ('matrix_scanner.exporters.result_exporter', 'MatrixResultExporter')
    ]
    
    for module_name, class_names in modules_to_test:
        try:
            exec(f"from {module_name} import {class_names}")
            print(f"✅ {module_name}")
        except ImportError as e:
            print(f"❌ {module_name} - {str(e)[:50]}...")
            imports_ok = False
        except Exception as e:
            print(f"⚠️ {module_name} - {str(e)[:50]}...")
    
    return imports_ok

def verify_functionality():
    """Verificar funcionalidad básica"""
    print("\n⚙️ VERIFYING BASIC FUNCTIONALITY")
    print("="*40)
    
    functionality_ok = True
    
    try:
        # Configurar paths
        current_dir = Path(__file__).parent
        src_dir = current_dir / "src"
        
        if str(src_dir) not in sys.path:
            sys.path.insert(0, str(src_dir))
        
        # Test configuración
        from matrix_scanner.config.settings import get_config
        config = get_config()
        print("✅ Configuration loading")
        
        # Test scanner
        from matrix_scanner.core.scanner import MatrixFileScanner
        scanner = MatrixFileScanner(config)
        print("✅ Scanner initialization")
        
        # Test comparador
        from matrix_scanner.core.comparator import MatrixComparator
        comparator = MatrixComparator(config)
        print("✅ Comparator initialization")
        
        # Test base de datos
        from matrix_scanner.database.db_manager import MatrixDatabaseManager
        db_manager = MatrixDatabaseManager(config)
        print("✅ Database initialization")
        
        # Test helpers
        from matrix_scanner.utils.helpers import MatrixHelpers
        size_str = MatrixHelpers.format_bytes(1024 * 1024)
        print(f"✅ Helpers functionality - {size_str}")
        
        print("✅ All basic functionality working!")
        
    except Exception as e:
        print(f"❌ Functionality test failed: {e}")
        functionality_ok = False
    
    return functionality_ok

def generate_final_report():
    """Generar reporte final"""
    print("\n📊 FINAL VERIFICATION REPORT")
    print("="*50)
    
    # Ejecutar verificaciones
    structure_ok = verify_structure()
    imports_ok = verify_imports()
    functionality_ok = verify_functionality()
    
    # Calcular puntuación
    total_tests = 3
    passed_tests = sum([structure_ok, imports_ok, functionality_ok])
    score_percentage = (passed_tests / total_tests) * 100
    
    print(f"\n🎯 VERIFICATION SUMMARY:")
    print(f"   📁 Project Structure: {'✅ PASS' if structure_ok else '❌ FAIL'}")
    print(f"   🔧 Module Imports: {'✅ PASS' if imports_ok else '❌ FAIL'}")
    print(f"   ⚙️ Basic Functionality: {'✅ PASS' if functionality_ok else '❌ FAIL'}")
    print(f"   📊 Overall Score: {passed_tests}/{total_tests} ({score_percentage:.0f}%)")
    
    if score_percentage >= 100:
        print(f"\n🟢 EXCELLENT - Matrix Scanner Enterprise is perfectly organized!")
        print(f"🚀 Ready for professional use and GitHub deployment!")
    elif score_percentage >= 80:
        print(f"\n🟡 GOOD - Matrix Scanner Enterprise is mostly ready!")
        print(f"🔧 Minor issues detected, but should work fine.")
    else:
        print(f"\n🔴 ISSUES DETECTED - Please review the errors above.")
        print(f"🛠️ Fix the issues before deploying.")
    
    return score_percentage >= 80

def show_usage_instructions():
    """Mostrar instrucciones de uso"""
    print(f"\n🚀 USAGE INSTRUCTIONS:")
    print(f"="*30)
    print(f"1. Run the application:")
    print(f"   python run_matrix_scanner.py")
    print(f"")
    print(f"2. Or use the main file:")
    print(f"   python matrix_scanner.py")
    print(f"")
    print(f"3. Install as package:")
    print(f"   pip install -e .")
    print(f"   python -m matrix_scanner")
    print(f"")
    print(f"4. Run tests:")
    print(f"   python test_organized.py")
    print(f"")
    print(f"5. Install dependencies:")
    print(f"   python scripts/install_dependencies.py")

def main():
    """Función principal"""
    print_banner()
    
    print("🔍 FINAL VERIFICATION OF MATRIX SCANNER ENTERPRISE")
    print("="*60)
    
    try:
        # Generar reporte final
        success = generate_final_report()
        
        # Mostrar instrucciones
        show_usage_instructions()
        
        print(f"\n📋 PROJECT INFORMATION:")
        print(f"   📁 Location: {Path(__file__).parent}")
        print(f"   📦 Package: matrix-scanner-enterprise")
        print(f"   🏷️ Version: 1.0.0")
        print(f"   👨‍💻 Developer: JoseL Enc. JoseTusabe")
        print(f"   📧 Email: dev@soloylibre.com")
        
        if success:
            print(f"\n🎉 MATRIX SCANNER ENTERPRISE IS READY!")
        else:
            print(f"\n⚠️ PLEASE FIX ISSUES BEFORE PROCEEDING")
        
        print("\n💻 Developed by JoseL Enc. JoseTusabe")
        print("📧 dev@soloylibre.com")
        print("🔮" + "="*70 + "🔮")
        
    except Exception as e:
        print(f"❌ Critical error during verification: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
