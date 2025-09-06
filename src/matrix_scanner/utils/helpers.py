"""
🔮 Matrix Scanner Enterprise - Helper Utilities
Desarrollado por JoseL Enc. JoseTusabe
Email: dev@soloylibre.com

Utilidades y funciones helper para Matrix Scanner Enterprise
"""

import os
import time
import hashlib
import threading
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any, Dict, List, Optional, Union

class MatrixHelpers:
    """Clase con utilidades helper para Matrix Scanner Enterprise"""
    
    @staticmethod
    def format_bytes(size_bytes: int) -> str:
        """
        Formatear bytes de forma legible
        
        Args:
            size_bytes: Tamaño en bytes
            
        Returns:
            String formateado (ej: "1.5 GB")
        """
        if size_bytes == 0:
            return "0 B"
        
        units = ['B', 'KB', 'MB', 'GB', 'TB', 'PB', 'EB']
        i = 0
        while size_bytes >= 1024 and i < len(units) - 1:
            size_bytes /= 1024
            i += 1
        
        if i == 0:
            return f"{size_bytes} {units[i]}"
        else:
            return f"{size_bytes:.2f} {units[i]}"
    
    @staticmethod
    def format_duration(seconds: float) -> str:
        """
        Formatear duración en formato legible
        
        Args:
            seconds: Duración en segundos
            
        Returns:
            String formateado (ej: "2h 30m 15s")
        """
        if seconds < 60:
            return f"{seconds:.1f}s"
        
        minutes = int(seconds // 60)
        remaining_seconds = seconds % 60
        
        if minutes < 60:
            return f"{minutes}m {remaining_seconds:.0f}s"
        
        hours = minutes // 60
        remaining_minutes = minutes % 60
        
        if hours < 24:
            return f"{hours}h {remaining_minutes}m"
        
        days = hours // 24
        remaining_hours = hours % 24
        
        return f"{days}d {remaining_hours}h"
    
    @staticmethod
    def format_number(number: Union[int, float]) -> str:
        """
        Formatear número con separadores de miles
        
        Args:
            number: Número a formatear
            
        Returns:
            String formateado (ej: "1,234,567")
        """
        if isinstance(number, float):
            return f"{number:,.2f}"
        else:
            return f"{number:,}"
    
    @staticmethod
    def calculate_percentage(part: Union[int, float], total: Union[int, float]) -> float:
        """
        Calcular porcentaje
        
        Args:
            part: Parte del total
            total: Total
            
        Returns:
            Porcentaje (0.0 - 100.0)
        """
        if total == 0:
            return 0.0
        return (part / total) * 100.0
    
    @staticmethod
    def safe_divide(numerator: Union[int, float], denominator: Union[int, float], 
                   default: Union[int, float] = 0) -> Union[int, float]:
        """
        División segura que evita división por cero
        
        Args:
            numerator: Numerador
            denominator: Denominador
            default: Valor por defecto si denominador es 0
            
        Returns:
            Resultado de la división o valor por defecto
        """
        if denominator == 0:
            return default
        return numerator / denominator
    
    @staticmethod
    def get_file_extension_category(extension: str) -> str:
        """
        Obtener categoría de archivo basada en extensión
        
        Args:
            extension: Extensión del archivo (con o sin punto)
            
        Returns:
            Categoría del archivo
        """
        ext = extension.lower().lstrip('.')
        
        categories = {
            'image': {
                'jpg', 'jpeg', 'png', 'gif', 'bmp', 'tiff', 'tif',
                'webp', 'svg', 'ico', 'raw', 'cr2', 'nef', 'arw',
                'dng', 'orf', 'rw2', 'pef', 'srw', 'x3f'
            },
            'video': {
                'mp4', 'avi', 'mkv', 'mov', 'wmv', 'flv', 'webm',
                'm4v', '3gp', 'ogv', 'ts', 'mts', 'm2ts', 'mpg',
                'mpeg', 'vob', 'rm', 'rmvb', 'asf'
            },
            'audio': {
                'mp3', 'wav', 'flac', 'aac', 'ogg', 'wma', 'm4a',
                'opus', 'aiff', 'au', 'ra', 'amr', 'ac3', 'dts'
            },
            'document': {
                'pdf', 'doc', 'docx', 'xls', 'xlsx', 'ppt', 'pptx',
                'txt', 'rtf', 'odt', 'ods', 'odp', 'pages', 'numbers',
                'key', 'epub', 'mobi', 'azw', 'azw3'
            },
            'archive': {
                'zip', 'rar', '7z', 'tar', 'gz', 'bz2', 'xz', 'lzma',
                'cab', 'iso', 'dmg', 'pkg', 'deb', 'rpm'
            },
            'code': {
                'py', 'js', 'html', 'css', 'java', 'cpp', 'c', 'h',
                'cs', 'php', 'rb', 'go', 'rs', 'swift', 'kt', 'scala',
                'sql', 'json', 'xml', 'yaml', 'yml', 'toml', 'ini'
            },
            'executable': {
                'exe', 'msi', 'app', 'deb', 'rpm', 'pkg', 'dmg',
                'run', 'bin', 'com', 'bat', 'cmd', 'sh', 'ps1'
            }
        }
        
        for category, extensions in categories.items():
            if ext in extensions:
                return category
        
        return 'other'
    
    @staticmethod
    def create_directory_safely(directory: Union[str, Path]) -> bool:
        """
        Crear directorio de forma segura
        
        Args:
            directory: Ruta del directorio a crear
            
        Returns:
            True si se creó exitosamente, False en caso contrario
        """
        try:
            Path(directory).mkdir(parents=True, exist_ok=True)
            return True
        except Exception as e:
            print(f"⚠️ Error creating directory {directory}: {e}")
            return False
    
    @staticmethod
    def is_path_accessible(path: Union[str, Path]) -> bool:
        """
        Verificar si una ruta es accesible
        
        Args:
            path: Ruta a verificar
            
        Returns:
            True si es accesible, False en caso contrario
        """
        try:
            path_obj = Path(path)
            return path_obj.exists() and os.access(path_obj, os.R_OK)
        except Exception:
            return False
    
    @staticmethod
    def get_directory_size(directory: Union[str, Path]) -> int:
        """
        Obtener tamaño total de un directorio
        
        Args:
            directory: Ruta del directorio
            
        Returns:
            Tamaño total en bytes
        """
        total_size = 0
        try:
            for dirpath, dirnames, filenames in os.walk(directory):
                for filename in filenames:
                    filepath = os.path.join(dirpath, filename)
                    try:
                        total_size += os.path.getsize(filepath)
                    except (OSError, FileNotFoundError):
                        continue
        except Exception:
            pass
        
        return total_size
    
    @staticmethod
    def calculate_hash_fast(data: bytes, algorithm: str = 'md5') -> str:
        """
        Calcular hash de datos de forma rápida
        
        Args:
            data: Datos a hashear
            algorithm: Algoritmo de hash ('md5', 'sha1', 'sha256')
            
        Returns:
            Hash hexadecimal
        """
        try:
            if algorithm == 'md5':
                return hashlib.md5(data).hexdigest()
            elif algorithm == 'sha1':
                return hashlib.sha1(data).hexdigest()
            elif algorithm == 'sha256':
                return hashlib.sha256(data).hexdigest()
            else:
                return hashlib.md5(data).hexdigest()  # Fallback
        except Exception:
            return ""
    
    @staticmethod
    def get_timestamp() -> str:
        """
        Obtener timestamp actual formateado
        
        Returns:
            Timestamp en formato YYYY-MM-DD HH:MM:SS
        """
        return datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    
    @staticmethod
    def get_timestamp_filename() -> str:
        """
        Obtener timestamp para nombres de archivo
        
        Returns:
            Timestamp en formato YYYYMMDD_HHMMSS
        """
        return datetime.now().strftime('%Y%m%d_%H%M%S')

class PerformanceMonitor:
    """Monitor de rendimiento para operaciones"""
    
    def __init__(self, name: str = "Operation"):
        self.name = name
        self.start_time = None
        self.end_time = None
        self.checkpoints = []
    
    def start(self):
        """Iniciar monitoreo"""
        self.start_time = time.time()
        self.checkpoints = []
        print(f"🚀 {self.name} started at {MatrixHelpers.get_timestamp()}")
    
    def checkpoint(self, description: str):
        """Agregar checkpoint"""
        if self.start_time is None:
            return
        
        current_time = time.time()
        elapsed = current_time - self.start_time
        self.checkpoints.append({
            'time': current_time,
            'elapsed': elapsed,
            'description': description
        })
        print(f"📍 {description} - {MatrixHelpers.format_duration(elapsed)}")
    
    def finish(self) -> float:
        """Finalizar monitoreo"""
        if self.start_time is None:
            return 0.0
        
        self.end_time = time.time()
        total_elapsed = self.end_time - self.start_time
        
        print(f"✅ {self.name} completed in {MatrixHelpers.format_duration(total_elapsed)}")
        
        return total_elapsed
    
    def get_summary(self) -> Dict[str, Any]:
        """Obtener resumen de rendimiento"""
        if self.start_time is None:
            return {}
        
        end_time = self.end_time or time.time()
        total_elapsed = end_time - self.start_time
        
        return {
            'name': self.name,
            'start_time': self.start_time,
            'end_time': end_time,
            'total_elapsed': total_elapsed,
            'total_elapsed_formatted': MatrixHelpers.format_duration(total_elapsed),
            'checkpoints': self.checkpoints,
            'checkpoint_count': len(self.checkpoints)
        }

class ThreadSafeCounter:
    """Contador thread-safe"""
    
    def __init__(self, initial_value: int = 0):
        self._value = initial_value
        self._lock = threading.Lock()
    
    def increment(self, amount: int = 1) -> int:
        """Incrementar contador"""
        with self._lock:
            self._value += amount
            return self._value
    
    def decrement(self, amount: int = 1) -> int:
        """Decrementar contador"""
        with self._lock:
            self._value -= amount
            return self._value
    
    def get(self) -> int:
        """Obtener valor actual"""
        with self._lock:
            return self._value
    
    def set(self, value: int) -> int:
        """Establecer valor"""
        with self._lock:
            self._value = value
            return self._value
    
    def reset(self) -> int:
        """Resetear a cero"""
        return self.set(0)

if __name__ == "__main__":
    # Test de utilidades
    print("🔮 Testing Matrix Helpers...")
    
    # Test formateo
    print(f"Bytes: {MatrixHelpers.format_bytes(1234567890)}")
    print(f"Duration: {MatrixHelpers.format_duration(3661.5)}")
    print(f"Number: {MatrixHelpers.format_number(1234567.89)}")
    print(f"Percentage: {MatrixHelpers.calculate_percentage(75, 100):.1f}%")
    
    # Test categorías
    print(f"Extension category: {MatrixHelpers.get_file_extension_category('.jpg')}")
    
    # Test monitor de rendimiento
    monitor = PerformanceMonitor("Test Operation")
    monitor.start()
    time.sleep(0.1)
    monitor.checkpoint("Checkpoint 1")
    time.sleep(0.1)
    monitor.checkpoint("Checkpoint 2")
    elapsed = monitor.finish()
    
    print(f"Monitor test: {elapsed:.2f}s")
    
    # Test contador thread-safe
    counter = ThreadSafeCounter()
    counter.increment(5)
    print(f"Counter: {counter.get()}")
    
    print("\n✅ Helper utilities test completed")
