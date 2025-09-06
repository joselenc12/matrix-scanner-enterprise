"""
🔮 Matrix Scanner Enterprise - Configuration Settings
Desarrollado por JoseL Enc. JoseTusabe
Email: dev@soloylibre.com
"""

import os
import json
from pathlib import Path
from dataclasses import dataclass, asdict
from typing import Dict, Any, Optional

@dataclass
class PerformanceConfig:
    """Configuración de rendimiento"""
    max_workers: int = 32
    chunk_size: int = 1000
    memory_limit_mb: int = 2048
    hash_chunk_size: int = 8192
    cache_size_mb: int = 500
    timeout_seconds: int = 30
    
@dataclass
class UIConfig:
    """Configuración de interfaz"""
    theme: str = "matrix_pro"
    animations: bool = True
    auto_save: bool = True
    window_width: int = 1800
    window_height: int = 1200
    font_family: str = "Courier New"
    animation_speed: int = 1000
    
@dataclass
class ScanningConfig:
    """Configuración de escaneo"""
    verify_checksums: bool = True
    detect_duplicates: bool = True
    include_hidden: bool = False
    include_subdirs: bool = True
    show_previews: bool = True
    auto_export: bool = False
    
@dataclass
class DatabaseConfig:
    """Configuración de base de datos"""
    db_path: str = "./data/matrix_scanner.db"
    backup_enabled: bool = True
    backup_interval_hours: int = 24
    max_sessions: int = 100
    vacuum_on_startup: bool = True
    
@dataclass
class LoggingConfig:
    """Configuración de logging"""
    level: str = "INFO"
    file_path: str = "./data/logs/matrix_scanner.log"
    max_file_size_mb: int = 10
    backup_count: int = 5
    console_output: bool = True

class MatrixConfig:
    """Configuración principal de Matrix Scanner Enterprise"""
    
    def __init__(self, config_path: Optional[str] = None):
        self.config_path = config_path or self._get_default_config_path()
        self.performance = PerformanceConfig()
        self.ui = UIConfig()
        self.scanning = ScanningConfig()
        self.database = DatabaseConfig()
        self.logging = LoggingConfig()
        
        # Cargar configuración desde archivo si existe
        self.load_config()
        
        # Aplicar variables de entorno
        self._apply_env_variables()
        
    def _get_default_config_path(self) -> str:
        """Obtener ruta por defecto del archivo de configuración"""
        # Buscar en el directorio config de la raíz del proyecto
        project_root = Path(__file__).parent.parent.parent
        config_file = project_root / "config" / "matrix_config.json"
        if config_file.exists():
            return str(config_file)
        # Fallback al directorio actual
        return str(Path(__file__).parent / "matrix_config.json")
    
    def _apply_env_variables(self):
        """Aplicar variables de entorno"""
        env_mappings = {
            'MATRIX_SCANNER_MAX_WORKERS': ('performance', 'max_workers', int),
            'MATRIX_SCANNER_CHUNK_SIZE': ('performance', 'chunk_size', int),
            'MATRIX_SCANNER_MEMORY_LIMIT': ('performance', 'memory_limit_mb', int),
            'MATRIX_SCANNER_DB_PATH': ('database', 'db_path', str),
            'MATRIX_SCANNER_LOG_LEVEL': ('logging', 'level', str),
            'MATRIX_SCANNER_THEME': ('ui', 'theme', str),
            'MATRIX_SCANNER_ANIMATIONS': ('ui', 'animations', lambda x: x.lower() == 'true'),
        }
        
        for env_var, (section, key, converter) in env_mappings.items():
            value = os.getenv(env_var)
            if value is not None:
                try:
                    converted_value = converter(value)
                    setattr(getattr(self, section), key, converted_value)
                except (ValueError, TypeError) as e:
                    print(f"⚠️ Error converting {env_var}={value}: {e}")
    
    def load_config(self) -> bool:
        """Cargar configuración desde archivo JSON"""
        try:
            if not os.path.exists(self.config_path):
                # Crear configuración por defecto
                self.save_config()
                return True
                
            with open(self.config_path, 'r', encoding='utf-8') as f:
                config_data = json.load(f)
            
            # Aplicar configuración cargada
            if 'performance' in config_data:
                self._update_dataclass(self.performance, config_data['performance'])
            if 'ui' in config_data:
                self._update_dataclass(self.ui, config_data['ui'])
            if 'scanning' in config_data:
                self._update_dataclass(self.scanning, config_data['scanning'])
            if 'database' in config_data:
                self._update_dataclass(self.database, config_data['database'])
            if 'logging' in config_data:
                self._update_dataclass(self.logging, config_data['logging'])
                
            print(f"✅ Configuration loaded from {self.config_path}")
            return True
            
        except Exception as e:
            print(f"⚠️ Error loading config: {e}")
            return False
    
    def save_config(self) -> bool:
        """Guardar configuración actual a archivo JSON"""
        try:
            # Crear directorio si no existe
            os.makedirs(os.path.dirname(self.config_path), exist_ok=True)
            
            config_data = {
                'performance': asdict(self.performance),
                'ui': asdict(self.ui),
                'scanning': asdict(self.scanning),
                'database': asdict(self.database),
                'logging': asdict(self.logging),
                '_metadata': {
                    'version': '1.0.0',
                    'created_by': 'Matrix Scanner Enterprise',
                    'developer': 'JoseL Enc. JoseTusabe',
                    'email': 'dev@soloylibre.com'
                }
            }
            
            with open(self.config_path, 'w', encoding='utf-8') as f:
                json.dump(config_data, f, indent=2, ensure_ascii=False)
            
            print(f"✅ Configuration saved to {self.config_path}")
            return True
            
        except Exception as e:
            print(f"⚠️ Error saving config: {e}")
            return False
    
    def _update_dataclass(self, dataclass_instance, data: Dict[str, Any]):
        """Actualizar dataclass con datos del diccionario"""
        for key, value in data.items():
            if hasattr(dataclass_instance, key):
                setattr(dataclass_instance, key, value)
    
    def get_work_directory(self) -> Path:
        """Obtener directorio de trabajo"""
        # Buscar directorio data en la raíz del proyecto
        project_root = Path(__file__).parent.parent.parent
        work_dir = project_root / "data"
        work_dir.mkdir(exist_ok=True)
        return work_dir
    
    def get_database_path(self) -> Path:
        """Obtener ruta de base de datos"""
        if os.path.isabs(self.database.db_path):
            return Path(self.database.db_path)
        else:
            return self.get_work_directory() / self.database.db_path
    
    def get_log_path(self) -> Path:
        """Obtener ruta de logs"""
        if os.path.isabs(self.logging.file_path):
            return Path(self.logging.file_path)
        else:
            return self.get_work_directory() / self.logging.file_path
    
    def validate_config(self) -> bool:
        """Validar configuración actual"""
        try:
            # Validar performance
            assert 1 <= self.performance.max_workers <= 128, "max_workers debe estar entre 1 y 128"
            assert 100 <= self.performance.chunk_size <= 10000, "chunk_size debe estar entre 100 y 10000"
            assert 512 <= self.performance.memory_limit_mb <= 16384, "memory_limit_mb debe estar entre 512 y 16384"
            
            # Validar UI
            assert self.ui.theme in ["matrix_pro", "dark", "light"], "tema no válido"
            assert 800 <= self.ui.window_width <= 4000, "window_width debe estar entre 800 y 4000"
            assert 600 <= self.ui.window_height <= 3000, "window_height debe estar entre 600 y 3000"
            
            # Validar logging
            assert self.logging.level in ["DEBUG", "INFO", "WARNING", "ERROR"], "nivel de log no válido"
            
            print("✅ Configuration validation passed")
            return True
            
        except AssertionError as e:
            print(f"❌ Configuration validation failed: {e}")
            return False
        except Exception as e:
            print(f"⚠️ Error during validation: {e}")
            return False
    
    def reset_to_defaults(self):
        """Resetear configuración a valores por defecto"""
        self.performance = PerformanceConfig()
        self.ui = UIConfig()
        self.scanning = ScanningConfig()
        self.database = DatabaseConfig()
        self.logging = LoggingConfig()
        print("🔄 Configuration reset to defaults")
    
    def get_summary(self) -> str:
        """Obtener resumen de configuración"""
        return f"""🔮 Matrix Scanner Enterprise Configuration Summary
{'='*60}
Performance:
  • Max Workers: {self.performance.max_workers}
  • Chunk Size: {self.performance.chunk_size:,}
  • Memory Limit: {self.performance.memory_limit_mb} MB
  • Cache Size: {self.performance.cache_size_mb} MB

UI:
  • Theme: {self.ui.theme}
  • Animations: {'Enabled' if self.ui.animations else 'Disabled'}
  • Window Size: {self.ui.window_width}x{self.ui.window_height}
  • Auto Save: {'Enabled' if self.ui.auto_save else 'Disabled'}

Scanning:
  • Verify Checksums: {'Yes' if self.scanning.verify_checksums else 'No'}
  • Detect Duplicates: {'Yes' if self.scanning.detect_duplicates else 'No'}
  • Include Hidden: {'Yes' if self.scanning.include_hidden else 'No'}
  • Include Subdirs: {'Yes' if self.scanning.include_subdirs else 'No'}

Database:
  • Path: {self.database.db_path}
  • Backup: {'Enabled' if self.database.backup_enabled else 'Disabled'}
  • Max Sessions: {self.database.max_sessions}

Logging:
  • Level: {self.logging.level}
  • File: {self.logging.file_path}
  • Console: {'Enabled' if self.logging.console_output else 'Disabled'}
{'='*60}"""

# Instancia global de configuración
config = MatrixConfig()

# Funciones de conveniencia
def get_config() -> MatrixConfig:
    """Obtener instancia de configuración global"""
    return config

def reload_config():
    """Recargar configuración desde archivo"""
    global config
    config.load_config()

def save_current_config():
    """Guardar configuración actual"""
    config.save_config()

if __name__ == "__main__":
    # Test de configuración
    print("🔮 Testing Matrix Scanner Configuration...")
    
    # Mostrar configuración actual
    print(config.get_summary())
    
    # Validar configuración
    config.validate_config()
    
    # Guardar configuración
    config.save_config()
    
    print("\n✅ Configuration test completed")
