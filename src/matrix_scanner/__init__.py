"""
🔮 Matrix Scanner Enterprise
Desarrollado por JoseL Enc. JoseTusabe
Email: dev@soloylibre.com

Professional Directory Comparator with Enterprise Features
"""

__version__ = "1.0.0"
__author__ = "JoseL Enc. JoseTusabe"
__email__ = "dev@soloylibre.com"
__description__ = "Professional Directory Comparator with Enterprise Features"

# Importaciones principales
try:
    from .config.settings import MatrixConfig, get_config
    from .core.scanner import MatrixFileScanner
    from .core.comparator import MatrixComparator
    from .core.advanced_filters import MatrixAdvancedFilters
    from .database.db_manager import MatrixDatabaseManager
    from .ui.matrix_interface import MatrixInterface
    from .ui.preview_manager import MatrixPreviewManager
    from .utils.helpers import MatrixHelpers
    from .exporters.result_exporter import MatrixResultExporter

    __all__ = [
        'MatrixConfig',
        'get_config',
        'MatrixFileScanner',
        'MatrixComparator',
        'MatrixAdvancedFilters',
        'MatrixDatabaseManager',
        'MatrixInterface',
        'MatrixPreviewManager',
        'MatrixResultExporter',
        'MatrixHelpers'
    ]

except ImportError as e:
    print(f"⚠️ Warning: Some Matrix Scanner modules could not be imported: {e}")
    __all__ = []

def main():
    """Función principal para ejecutar Matrix Scanner Enterprise"""
    try:
        from .config.settings import get_config
        from .ui.matrix_interface import MatrixInterface

        # Cargar configuración
        config = get_config()

        # Crear y ejecutar interfaz
        interface = MatrixInterface(config)
        interface.run()

    except Exception as e:
        print(f"❌ Error running Matrix Scanner Enterprise: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()