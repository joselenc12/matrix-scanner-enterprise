"""
🔮 Matrix Scanner Enterprise - Core Scanner Module
Desarrollado por JoseL Enc. JoseTusabe
Email: dev@soloylibre.com

Módulo principal de escaneo optimizado para millones de archivos
"""

import os
import hashlib
import mmap
import time
import threading
from pathlib import Path
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import List, Dict, Any, Optional, Callable
import psutil
import gc

class MatrixFileScanner:
    """Scanner de archivos ultra optimizado para Matrix Scanner Enterprise"""
    
    def __init__(self, config):
        self.config = config
        self.cancel_requested = False
        self.stats = {
            'files_processed': 0,
            'bytes_processed': 0,
            'errors': 0,
            'start_time': None,
            'memory_peak': 0
        }
        
        # Pool de threads reutilizable
        self.executor = None
        self.lock = threading.Lock()
        
    def scan_directory(self, directory: str, session_id: str, 
                      progress_callback: Optional[Callable] = None) -> List[Dict[str, Any]]:
        """
        Escanear directorio de forma optimizada
        
        Args:
            directory: Ruta del directorio a escanear
            session_id: ID de la sesión de escaneo
            progress_callback: Función de callback para progreso
            
        Returns:
            Lista de información de archivos
        """
        print(f"🔍 Starting optimized scan: {directory}")
        
        self.cancel_requested = False
        self.stats['start_time'] = time.time()
        self.stats['files_processed'] = 0
        self.stats['bytes_processed'] = 0
        self.stats['errors'] = 0
        
        try:
            # Fase 1: Enumerar archivos rápidamente
            if progress_callback:
                progress_callback("Enumerating files...", 5)
            
            file_paths = self._enumerate_files_fast(directory)
            total_files = len(file_paths)
            
            if total_files == 0:
                print("📁 No files found in directory")
                return []
            
            print(f"📊 Found {total_files:,} files to process")
            
            # Fase 2: Procesar archivos en chunks optimizados
            all_file_data = []
            chunk_size = self.config.performance.chunk_size
            
            with ThreadPoolExecutor(max_workers=self.config.performance.max_workers) as executor:
                self.executor = executor
                
                for i in range(0, total_files, chunk_size):
                    if self.cancel_requested:
                        print("⚠️ Scan cancelled by user")
                        break
                    
                    chunk = file_paths[i:i + chunk_size]
                    chunk_num = i // chunk_size + 1
                    total_chunks = (total_files - 1) // chunk_size + 1
                    
                    progress = 5 + (i / total_files) * 90  # 5-95%
                    
                    if progress_callback:
                        progress_callback(
                            f"Processing chunk {chunk_num}/{total_chunks} ({len(chunk)} files)",
                            progress
                        )
                    
                    # Procesar chunk
                    chunk_data = self._process_chunk_optimized(chunk, Path(directory), executor)
                    
                    if chunk_data:
                        all_file_data.extend(chunk_data)
                    
                    # Monitoreo de memoria
                    self._monitor_memory()
                    
                    # Limpieza periódica
                    if chunk_num % 10 == 0:
                        gc.collect()
            
            if progress_callback:
                progress_callback("Scan completed", 100)
            
            elapsed = time.time() - self.stats['start_time']
            print(f"✅ Scan completed in {elapsed:.2f}s")
            print(f"📊 Processed {self.stats['files_processed']:,} files")
            print(f"💾 Total size: {self._format_bytes(self.stats['bytes_processed'])}")
            print(f"⚠️ Errors: {self.stats['errors']}")
            
            return all_file_data
            
        except Exception as e:
            print(f"🔴 Critical error during scan: {e}")
            return []
        finally:
            self.executor = None
    
    def _enumerate_files_fast(self, directory: str) -> List[Path]:
        """Enumeración ultra rápida de archivos"""
        file_paths = []
        dir_path = Path(directory)
        
        try:
            if self.config.scanning.include_subdirs:
                # Usar os.walk optimizado para directorios grandes
                for root, dirs, files in os.walk(directory, followlinks=False):
                    if self.cancel_requested:
                        break
                    
                    # Filtrar directorios ocultos
                    if not self.config.scanning.include_hidden:
                        dirs[:] = [d for d in dirs if not d.startswith('.')]
                    
                    for file in files:
                        if self.cancel_requested:
                            break
                        
                        if not self.config.scanning.include_hidden and file.startswith('.'):
                            continue
                        
                        file_path = Path(root) / file
                        if file_path.is_file():
                            file_paths.append(file_path)
            else:
                # Solo archivos en directorio raíz
                for item in dir_path.iterdir():
                    if self.cancel_requested:
                        break
                    
                    if item.is_file():
                        if not self.config.scanning.include_hidden and item.name.startswith('.'):
                            continue
                        file_paths.append(item)
        
        except Exception as e:
            print(f"⚠️ Error enumerating files: {e}")
        
        return file_paths
    
    def _process_chunk_optimized(self, file_paths: List[Path], base_dir: Path, 
                               executor: ThreadPoolExecutor) -> List[Dict[str, Any]]:
        """Procesar chunk de archivos con threading optimizado"""
        chunk_data = []
        
        # Crear futures para procesamiento paralelo
        future_to_path = {
            executor.submit(self._analyze_file_optimized, path, base_dir): path
            for path in file_paths
        }
        
        # Procesar resultados conforme se completan
        for future in as_completed(future_to_path, timeout=self.config.performance.timeout_seconds):
            if self.cancel_requested:
                break
            
            try:
                file_info = future.result(timeout=5)  # 5s timeout por archivo
                if file_info:
                    chunk_data.append(file_info)
                    self.stats['files_processed'] += 1
                    self.stats['bytes_processed'] += file_info.get('size', 0)
                    
            except Exception as e:
                self.stats['errors'] += 1
                path = future_to_path[future]
                print(f"⚠️ Error processing {path.name}: {str(e)[:100]}")
        
        return chunk_data
    
    def _analyze_file_optimized(self, file_path: Path, base_dir: Path) -> Optional[Dict[str, Any]]:
        """Analizar archivo individual de forma ultra optimizada"""
        try:
            # Obtener información básica del archivo
            stat_info = file_path.stat()
            rel_path = file_path.relative_to(base_dir)
            
            file_info = {
                'name': file_path.name,
                'full_path': str(file_path),
                'rel_path': str(rel_path),
                'size': stat_info.st_size,
                'size_formatted': self._format_bytes(stat_info.st_size),
                'modified': datetime.fromtimestamp(stat_info.st_mtime),
                'modified_str': datetime.fromtimestamp(stat_info.st_mtime).strftime('%Y-%m-%d %H:%M:%S'),
                'extension': file_path.suffix.lower(),
                'is_image': self._is_image_file(file_path.suffix.lower()),
                'is_video': self._is_video_file(file_path.suffix.lower()),
                'is_audio': self._is_audio_file(file_path.suffix.lower()),
                'is_document': self._is_document_file(file_path.suffix.lower())
            }
            
            # Calcular checksum si está habilitado
            if self.config.scanning.verify_checksums:
                file_info['checksum'] = self._calculate_checksum_ultra_fast(file_path)
            
            return file_info
            
        except (OSError, PermissionError, FileNotFoundError):
            # Errores comunes - no logear para evitar spam
            return None
        except Exception as e:
            # Errores inesperados
            print(f"⚠️ Unexpected error analyzing {file_path.name}: {str(e)[:100]}")
            return None
    
    def _calculate_checksum_ultra_fast(self, file_path: Path) -> Optional[str]:
        """Calcular checksum de forma ultra optimizada"""
        try:
            file_size = file_path.stat().st_size
            
            # Para archivos muy pequeños (<1KB), usar método simple
            if file_size < 1024:
                return self._calculate_checksum_small(file_path)
            
            # Para archivos medianos (1KB-10MB), usar método estándar
            elif file_size < 10 * 1024 * 1024:
                return self._calculate_checksum_medium(file_path)
            
            # Para archivos grandes (>10MB), usar memory mapping
            else:
                return self._calculate_checksum_large(file_path)
                
        except Exception:
            return None
    
    def _calculate_checksum_small(self, file_path: Path) -> Optional[str]:
        """Checksum para archivos pequeños"""
        try:
            with open(file_path, 'rb') as f:
                return hashlib.md5(f.read()).hexdigest()
        except Exception:
            return None
    
    def _calculate_checksum_medium(self, file_path: Path) -> Optional[str]:
        """Checksum para archivos medianos"""
        try:
            hash_md5 = hashlib.md5()
            with open(file_path, 'rb') as f:
                for chunk in iter(lambda: f.read(self.config.performance.hash_chunk_size), b""):
                    if self.cancel_requested:
                        return None
                    hash_md5.update(chunk)
            return hash_md5.hexdigest()
        except Exception:
            return None
    
    def _calculate_checksum_large(self, file_path: Path) -> Optional[str]:
        """Checksum para archivos grandes usando memory mapping"""
        try:
            hash_md5 = hashlib.md5()
            with open(file_path, 'rb') as f:
                with mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ) as mm:
                    chunk_size = self.config.performance.hash_chunk_size
                    for i in range(0, len(mm), chunk_size):
                        if self.cancel_requested:
                            return None
                        chunk = mm[i:i + chunk_size]
                        hash_md5.update(chunk)
            return hash_md5.hexdigest()
        except Exception:
            return None
    
    def _is_image_file(self, extension: str) -> bool:
        """Verificar si es archivo de imagen"""
        image_extensions = {
            '.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.tif',
            '.webp', '.svg', '.ico', '.raw', '.cr2', '.nef', '.arw',
            '.dng', '.orf', '.rw2', '.pef', '.srw', '.x3f'
        }
        return extension in image_extensions
    
    def _is_video_file(self, extension: str) -> bool:
        """Verificar si es archivo de video"""
        video_extensions = {
            '.mp4', '.avi', '.mkv', '.mov', '.wmv', '.flv', '.webm',
            '.m4v', '.3gp', '.ogv', '.ts', '.mts', '.m2ts'
        }
        return extension in video_extensions
    
    def _is_audio_file(self, extension: str) -> bool:
        """Verificar si es archivo de audio"""
        audio_extensions = {
            '.mp3', '.wav', '.flac', '.aac', '.ogg', '.wma', '.m4a',
            '.opus', '.aiff', '.au', '.ra', '.amr'
        }
        return extension in audio_extensions
    
    def _is_document_file(self, extension: str) -> bool:
        """Verificar si es archivo de documento"""
        document_extensions = {
            '.pdf', '.doc', '.docx', '.xls', '.xlsx', '.ppt', '.pptx',
            '.txt', '.rtf', '.odt', '.ods', '.odp', '.pages', '.numbers',
            '.key', '.epub', '.mobi'
        }
        return extension in document_extensions
    
    def _format_bytes(self, size_bytes: int) -> str:
        """Formatear bytes de forma legible"""
        if size_bytes == 0:
            return "0 B"
        
        units = ['B', 'KB', 'MB', 'GB', 'TB', 'PB']
        i = 0
        while size_bytes >= 1024 and i < len(units) - 1:
            size_bytes /= 1024
            i += 1
        
        return f"{size_bytes:.2f} {units[i]}"
    
    def _monitor_memory(self):
        """Monitorear uso de memoria"""
        try:
            process = psutil.Process()
            memory_mb = process.memory_info().rss / 1024 / 1024
            self.stats['memory_peak'] = max(self.stats['memory_peak'], memory_mb)
            
            # Si el uso de memoria es muy alto, forzar limpieza
            if memory_mb > self.config.performance.memory_limit_mb * 0.8:
                print(f"⚠️ High memory usage: {memory_mb:.1f}MB - forcing cleanup")
                gc.collect()
                
        except Exception:
            pass  # Ignorar errores de monitoreo
    
    def cancel_scan(self):
        """Cancelar escaneo en progreso"""
        self.cancel_requested = True
        print("🛑 Scan cancellation requested")
    
    def get_stats(self) -> Dict[str, Any]:
        """Obtener estadísticas de rendimiento"""
        if self.stats['start_time']:
            elapsed = time.time() - self.stats['start_time']
            files_per_sec = self.stats['files_processed'] / elapsed if elapsed > 0 else 0
            bytes_per_sec = self.stats['bytes_processed'] / elapsed if elapsed > 0 else 0
            
            return {
                **self.stats,
                'elapsed_time': elapsed,
                'files_per_second': files_per_sec,
                'bytes_per_second': bytes_per_sec,
                'throughput': self._format_bytes(bytes_per_sec) + '/s',
                'memory_peak_mb': self.stats['memory_peak']
            }
        return self.stats

if __name__ == "__main__":
    # Test del scanner
    try:
        from config.settings import get_config
    except ImportError:
        import sys
        from pathlib import Path
        sys.path.insert(0, str(Path(__file__).parent.parent))
        from config.settings import get_config

    config = get_config()
    scanner = MatrixFileScanner(config)
    
    print("🔮 Testing Matrix File Scanner...")
    
    # Test con directorio actual
    test_dir = "."
    results = scanner.scan_directory(test_dir, "test_session")
    
    print(f"\n📊 Scan Results:")
    print(f"Files found: {len(results)}")
    
    stats = scanner.get_stats()
    print(f"Performance: {stats['files_per_second']:.1f} files/sec")
    print(f"Memory peak: {stats['memory_peak_mb']:.1f} MB")
    
    print("\n✅ Scanner test completed")
