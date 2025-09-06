"""
🔮 Matrix Scanner Enterprise - Database Manager
Desarrollado por JoseL Enc. JoseTusabe
Email: dev@soloylibre.com

Sistema de base de datos ultra optimizado con SQLite
"""

import sqlite3
import json
import threading
import time
from datetime import datetime
from pathlib import Path
from contextlib import contextmanager
from typing import List, Dict, Any, Optional, Tuple
import uuid

class MatrixDatabaseManager:
    """Gestor de base de datos ultra optimizado para Matrix Scanner Enterprise"""
    
    def __init__(self, config):
        self.config = config
        self.db_path = config.get_database_path()
        self.lock = threading.RLock()  # Reentrant lock para operaciones complejas
        
        # Crear directorio de base de datos si no existe
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        
        # Inicializar base de datos
        self.init_database()
        
        # Configurar optimizaciones
        self._configure_database()
        
        print(f"✅ Database initialized: {self.db_path}")
    
    def init_database(self):
        """Inicializar esquema de base de datos optimizado"""
        with self.get_connection() as conn:
            # Habilitar WAL mode para mejor concurrencia
            conn.execute("PRAGMA journal_mode=WAL")
            conn.execute("PRAGMA synchronous=NORMAL")
            conn.execute("PRAGMA cache_size=10000")
            conn.execute("PRAGMA temp_store=MEMORY")
            
            # Tabla de sesiones de escaneo
            conn.execute('''
                CREATE TABLE IF NOT EXISTS scan_sessions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    session_id TEXT UNIQUE NOT NULL,
                    directory_a TEXT NOT NULL,
                    directory_b TEXT NOT NULL,
                    start_time TIMESTAMP NOT NULL,
                    end_time TIMESTAMP,
                    status TEXT DEFAULT 'STARTED',
                    total_files_a INTEGER DEFAULT 0,
                    total_files_b INTEGER DEFAULT 0,
                    common_files INTEGER DEFAULT 0,
                    different_files INTEGER DEFAULT 0,
                    duplicates_found INTEGER DEFAULT 0,
                    config_json TEXT,
                    performance_stats TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # Tabla de archivos escaneados (optimizada)
            conn.execute('''
                CREATE TABLE IF NOT EXISTS scanned_files (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    session_id TEXT NOT NULL,
                    directory_type TEXT NOT NULL,
                    file_name TEXT NOT NULL,
                    file_path TEXT NOT NULL,
                    relative_path TEXT NOT NULL,
                    file_size INTEGER NOT NULL,
                    file_hash TEXT,
                    modified_time TIMESTAMP NOT NULL,
                    file_extension TEXT,
                    is_image BOOLEAN DEFAULT 0,
                    is_video BOOLEAN DEFAULT 0,
                    is_audio BOOLEAN DEFAULT 0,
                    is_document BOOLEAN DEFAULT 0,
                    scan_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (session_id) REFERENCES scan_sessions (session_id)
                )
            ''')
            
            # Tabla de comparaciones
            conn.execute('''
                CREATE TABLE IF NOT EXISTS file_comparisons (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    session_id TEXT NOT NULL,
                    file_a_id INTEGER,
                    file_b_id INTEGER,
                    comparison_type TEXT NOT NULL,
                    similarity_score REAL DEFAULT 0.0,
                    differences TEXT,
                    comparison_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (session_id) REFERENCES scan_sessions (session_id),
                    FOREIGN KEY (file_a_id) REFERENCES scanned_files (id),
                    FOREIGN KEY (file_b_id) REFERENCES scanned_files (id)
                )
            ''')
            
            # Tabla de duplicados de imágenes
            conn.execute('''
                CREATE TABLE IF NOT EXISTS image_duplicates (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    session_id TEXT NOT NULL,
                    group_id INTEGER NOT NULL,
                    image_a_id INTEGER,
                    image_b_id INTEGER,
                    similarity_percentage REAL NOT NULL,
                    preview_path_a TEXT,
                    preview_path_b TEXT,
                    detection_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (session_id) REFERENCES scan_sessions (session_id),
                    FOREIGN KEY (image_a_id) REFERENCES scanned_files (id),
                    FOREIGN KEY (image_b_id) REFERENCES scanned_files (id)
                )
            ''')
            
            # Tabla de estadísticas de rendimiento
            conn.execute('''
                CREATE TABLE IF NOT EXISTS performance_metrics (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    session_id TEXT NOT NULL,
                    metric_name TEXT NOT NULL,
                    metric_value REAL NOT NULL,
                    metric_unit TEXT,
                    recorded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (session_id) REFERENCES scan_sessions (session_id)
                )
            ''')
            
            # Crear índices optimizados
            self._create_indexes(conn)
            
            conn.commit()
    
    def _create_indexes(self, conn):
        """Crear índices optimizados para consultas rápidas"""
        indexes = [
            # Índices principales
            "CREATE INDEX IF NOT EXISTS idx_session_id ON scanned_files (session_id)",
            "CREATE INDEX IF NOT EXISTS idx_file_hash ON scanned_files (file_hash)",
            "CREATE INDEX IF NOT EXISTS idx_file_size ON scanned_files (file_size)",
            "CREATE INDEX IF NOT EXISTS idx_relative_path ON scanned_files (relative_path)",
            "CREATE INDEX IF NOT EXISTS idx_file_extension ON scanned_files (file_extension)",
            "CREATE INDEX IF NOT EXISTS idx_is_image ON scanned_files (is_image)",
            "CREATE INDEX IF NOT EXISTS idx_directory_type ON scanned_files (directory_type)",
            
            # Índices compuestos
            "CREATE INDEX IF NOT EXISTS idx_session_dir_type ON scanned_files (session_id, directory_type)",
            "CREATE INDEX IF NOT EXISTS idx_hash_size ON scanned_files (file_hash, file_size)",
            "CREATE INDEX IF NOT EXISTS idx_session_comparison ON file_comparisons (session_id, comparison_type)",
            "CREATE INDEX IF NOT EXISTS idx_duplicate_group ON image_duplicates (session_id, group_id)",
            
            # Índices de rendimiento
            "CREATE INDEX IF NOT EXISTS idx_session_status ON scan_sessions (status)",
            "CREATE INDEX IF NOT EXISTS idx_session_start_time ON scan_sessions (start_time)",
            "CREATE INDEX IF NOT EXISTS idx_performance_session ON performance_metrics (session_id, metric_name)"
        ]
        
        for index_sql in indexes:
            try:
                conn.execute(index_sql)
            except sqlite3.Error as e:
                print(f"⚠️ Warning creating index: {e}")
    
    def _configure_database(self):
        """Configurar optimizaciones de base de datos"""
        with self.get_connection() as conn:
            # Configuraciones de rendimiento
            conn.execute("PRAGMA cache_size=20000")  # 20MB cache
            conn.execute("PRAGMA temp_store=MEMORY")
            conn.execute("PRAGMA mmap_size=268435456")  # 256MB mmap
            conn.execute("PRAGMA optimize")
    
    @contextmanager
    def get_connection(self):
        """Context manager para conexiones thread-safe"""
        with self.lock:
            conn = sqlite3.connect(
                self.db_path, 
                timeout=30.0,
                check_same_thread=False
            )
            conn.row_factory = sqlite3.Row
            
            # Configuraciones por conexión
            conn.execute("PRAGMA foreign_keys=ON")
            
            try:
                yield conn
            finally:
                conn.close()
    
    def create_session(self, session_id: str, dir_a: str, dir_b: str, config: Dict[str, Any]) -> bool:
        """Crear nueva sesión de escaneo"""
        try:
            with self.get_connection() as conn:
                conn.execute('''
                    INSERT OR REPLACE INTO scan_sessions 
                    (session_id, directory_a, directory_b, start_time, status, config_json)
                    VALUES (?, ?, ?, ?, ?, ?)
                ''', (
                    session_id, 
                    dir_a, 
                    dir_b, 
                    datetime.now(), 
                    'STARTED', 
                    json.dumps(config)
                ))
                conn.commit()
                
            print(f"✅ Session created: {session_id}")
            return True
            
        except Exception as e:
            print(f"🔴 Error creating session: {e}")
            return False
    
    def save_files_batch(self, session_id: str, files_data: List[Dict[str, Any]], 
                        directory_type: str, batch_size: int = 1000) -> bool:
        """Guardar lote de archivos de forma ultra optimizada"""
        try:
            total_files = len(files_data)
            print(f"💾 Saving {total_files:,} files for {directory_type} in batches of {batch_size}")
            
            with self.get_connection() as conn:
                # Preparar datos para inserción
                for i in range(0, total_files, batch_size):
                    batch = files_data[i:i + batch_size]
                    
                    data_to_insert = []
                    for file_info in batch:
                        data_to_insert.append((
                            session_id,
                            directory_type,
                            file_info.get('name', ''),
                            file_info.get('full_path', ''),
                            file_info.get('rel_path', ''),
                            file_info.get('size', 0),
                            file_info.get('checksum', ''),
                            file_info.get('modified', datetime.now()),
                            file_info.get('extension', ''),
                            file_info.get('is_image', False),
                            file_info.get('is_video', False),
                            file_info.get('is_audio', False),
                            file_info.get('is_document', False),
                            datetime.now()
                        ))
                    
                    # Inserción por lotes
                    conn.executemany('''
                        INSERT INTO scanned_files 
                        (session_id, directory_type, file_name, file_path, relative_path, 
                         file_size, file_hash, modified_time, file_extension, 
                         is_image, is_video, is_audio, is_document, scan_time)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    ''', data_to_insert)
                    
                    print(f"💾 Saved batch {i//batch_size + 1}/{(total_files-1)//batch_size + 1}")
                
                conn.commit()
                
            print(f"✅ Successfully saved {total_files:,} files")
            return True
            
        except Exception as e:
            print(f"🔴 Error saving files batch: {e}")
            return False
    
    def save_comparisons_batch(self, session_id: str, comparisons_data: List[Dict[str, Any]]) -> bool:
        """Guardar lote de comparaciones"""
        try:
            if not comparisons_data:
                return True
                
            with self.get_connection() as conn:
                data_to_insert = []
                for comp in comparisons_data:
                    data_to_insert.append((
                        session_id,
                        comp.get('file_a_id'),
                        comp.get('file_b_id'),
                        comp.get('type', 'unknown'),
                        comp.get('similarity', 0.0),
                        comp.get('differences', '')
                    ))
                
                conn.executemany('''
                    INSERT INTO file_comparisons 
                    (session_id, file_a_id, file_b_id, comparison_type, similarity_score, differences)
                    VALUES (?, ?, ?, ?, ?, ?)
                ''', data_to_insert)
                
                conn.commit()
                
            print(f"✅ Saved {len(comparisons_data):,} comparisons")
            return True
            
        except Exception as e:
            print(f"🔴 Error saving comparisons: {e}")
            return False
    
    def save_duplicates_batch(self, session_id: str, duplicates_data: List[Dict[str, Any]]) -> bool:
        """Guardar lote de duplicados de imágenes"""
        try:
            if not duplicates_data:
                return True
                
            with self.get_connection() as conn:
                data_to_insert = []
                for dup in duplicates_data:
                    data_to_insert.append((
                        session_id,
                        dup.get('group_id', 0),
                        dup.get('image_a_id'),
                        dup.get('image_b_id'),
                        dup.get('similarity_percentage', 0.0),
                        dup.get('preview_path_a', ''),
                        dup.get('preview_path_b', '')
                    ))
                
                conn.executemany('''
                    INSERT INTO image_duplicates 
                    (session_id, group_id, image_a_id, image_b_id, 
                     similarity_percentage, preview_path_a, preview_path_b)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                ''', data_to_insert)
                
                conn.commit()
                
            print(f"✅ Saved {len(duplicates_data):,} duplicates")
            return True
            
        except Exception as e:
            print(f"🔴 Error saving duplicates: {e}")
            return False
    
    def update_session_stats(self, session_id: str, stats: Dict[str, Any]) -> bool:
        """Actualizar estadísticas de sesión"""
        try:
            with self.get_connection() as conn:
                conn.execute('''
                    UPDATE scan_sessions SET
                    end_time = ?,
                    status = ?,
                    total_files_a = ?,
                    total_files_b = ?,
                    common_files = ?,
                    different_files = ?,
                    duplicates_found = ?,
                    performance_stats = ?
                    WHERE session_id = ?
                ''', (
                    datetime.now(),
                    stats.get('status', 'COMPLETED'),
                    stats.get('total_a', 0),
                    stats.get('total_b', 0),
                    stats.get('common', 0),
                    stats.get('different', 0),
                    stats.get('duplicates', 0),
                    json.dumps(stats.get('performance', {})),
                    session_id
                ))
                conn.commit()
                
            return True
            
        except Exception as e:
            print(f"🔴 Error updating session stats: {e}")
            return False
    
    def get_session_files(self, session_id: str, directory_type: Optional[str] = None) -> List[Dict[str, Any]]:
        """Obtener archivos de una sesión"""
        try:
            with self.get_connection() as conn:
                if directory_type:
                    cursor = conn.execute('''
                        SELECT * FROM scanned_files 
                        WHERE session_id = ? AND directory_type = ?
                        ORDER BY relative_path
                    ''', (session_id, directory_type))
                else:
                    cursor = conn.execute('''
                        SELECT * FROM scanned_files 
                        WHERE session_id = ?
                        ORDER BY directory_type, relative_path
                    ''', (session_id,))
                
                return [dict(row) for row in cursor.fetchall()]
                
        except Exception as e:
            print(f"🔴 Error getting session files: {e}")
            return []
    
    def get_session_summary(self, session_id: str) -> Optional[Dict[str, Any]]:
        """Obtener resumen de sesión"""
        try:
            with self.get_connection() as conn:
                # Datos de sesión
                session_row = conn.execute(
                    'SELECT * FROM scan_sessions WHERE session_id = ?', 
                    (session_id,)
                ).fetchone()
                
                if not session_row:
                    return None
                
                session_data = dict(session_row)
                
                # Estadísticas adicionales
                stats = conn.execute('''
                    SELECT 
                        COUNT(*) as total_files,
                        SUM(file_size) as total_size,
                        COUNT(DISTINCT file_extension) as unique_extensions,
                        SUM(CASE WHEN is_image = 1 THEN 1 ELSE 0 END) as image_count,
                        SUM(CASE WHEN is_video = 1 THEN 1 ELSE 0 END) as video_count,
                        SUM(CASE WHEN is_audio = 1 THEN 1 ELSE 0 END) as audio_count,
                        SUM(CASE WHEN is_document = 1 THEN 1 ELSE 0 END) as document_count
                    FROM scanned_files 
                    WHERE session_id = ?
                ''', (session_id,)).fetchone()
                
                session_data['file_stats'] = dict(stats) if stats else {}
                
                return session_data
                
        except Exception as e:
            print(f"🔴 Error getting session summary: {e}")
            return None
    
    def cleanup_old_sessions(self, days_old: int = 30) -> bool:
        """Limpiar sesiones antiguas"""
        try:
            cutoff_date = datetime.now().timestamp() - (days_old * 24 * 3600)
            
            with self.get_connection() as conn:
                # Obtener sesiones a eliminar
                old_sessions = conn.execute('''
                    SELECT session_id FROM scan_sessions 
                    WHERE start_time < datetime(?, 'unixepoch')
                ''', (cutoff_date,)).fetchall()
                
                if not old_sessions:
                    print("✅ No old sessions to cleanup")
                    return True
                
                session_ids = [row[0] for row in old_sessions]
                
                # Eliminar en orden correcto (por foreign keys)
                for table in ['performance_metrics', 'image_duplicates', 'file_comparisons', 'scanned_files', 'scan_sessions']:
                    conn.execute(f'DELETE FROM {table} WHERE session_id IN ({",".join(["?"] * len(session_ids))})', session_ids)
                
                conn.commit()
                
            print(f"✅ Cleaned up {len(session_ids)} old sessions")
            return True
            
        except Exception as e:
            print(f"🔴 Error cleaning up old sessions: {e}")
            return False
    
    def vacuum_database(self) -> bool:
        """Optimizar base de datos"""
        try:
            with self.get_connection() as conn:
                conn.execute("VACUUM")
                conn.execute("PRAGMA optimize")
                
            print("✅ Database optimized")
            return True
            
        except Exception as e:
            print(f"🔴 Error optimizing database: {e}")
            return False
    
    def get_database_stats(self) -> Dict[str, Any]:
        """Obtener estadísticas de la base de datos"""
        try:
            with self.get_connection() as conn:
                stats = {}
                
                # Tamaño de archivo
                stats['file_size_mb'] = self.db_path.stat().st_size / 1024 / 1024
                
                # Conteos de tablas
                tables = ['scan_sessions', 'scanned_files', 'file_comparisons', 'image_duplicates', 'performance_metrics']
                for table in tables:
                    count = conn.execute(f'SELECT COUNT(*) FROM {table}').fetchone()[0]
                    stats[f'{table}_count'] = count
                
                # Información de esquema
                stats['sqlite_version'] = conn.execute('SELECT sqlite_version()').fetchone()[0]
                
                return stats
                
        except Exception as e:
            print(f"🔴 Error getting database stats: {e}")
            return {}

if __name__ == "__main__":
    # Test del database manager
    try:
        from config.settings import get_config
    except ImportError:
        import sys
        from pathlib import Path
        sys.path.insert(0, str(Path(__file__).parent.parent))
        from config.settings import get_config

    config = get_config()
    db_manager = MatrixDatabaseManager(config)
    
    print("🔮 Testing Matrix Database Manager...")
    
    # Test crear sesión
    test_session = str(uuid.uuid4())
    success = db_manager.create_session(test_session, "/test/a", "/test/b", {"test": True})
    print(f"Create session: {'✅' if success else '❌'}")
    
    # Test estadísticas
    stats = db_manager.get_database_stats()
    print(f"Database size: {stats.get('file_size_mb', 0):.2f} MB")
    
    print("\n✅ Database manager test completed")
