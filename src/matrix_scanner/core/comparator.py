"""
🔮 Matrix Scanner Enterprise - Advanced Comparator
Desarrollado por JoseL Enc. JoseTusabe
Email: dev@soloylibre.com

Módulo de comparación ultra optimizado con algoritmos avanzados
"""

import time
import threading
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import List, Dict, Any, Optional, Callable

try:
    from PIL import Image, ImageTk
    PILLOW_AVAILABLE = True
except ImportError:
    PILLOW_AVAILABLE = False

class MatrixComparator:
    """Comparador Matrix Enterprise ultra optimizado"""
    
    def __init__(self, config):
        self.config = config
        self.cancel_requested = False
        
        # Resultados de comparación
        self.comparison_results = {
            'common_files': [],
            'only_in_a': [],
            'only_in_b': [],
            'different_files': [],
            'image_duplicates': [],
            'stats': {}
        }
        
        # Estadísticas de rendimiento
        self.stats = {
            'comparisons_made': 0,
            'duplicates_found': 0,
            'start_time': None,
            'processing_time': 0
        }
    
    def compare_directories(self, session_id: str, files_a: List[Dict[str, Any]], 
                           files_b: List[Dict[str, Any]], 
                           progress_callback: Optional[Callable] = None) -> Optional[Dict[str, Any]]:
        """
        Comparar directorios de forma ultra optimizada
        
        Args:
            session_id: ID de la sesión
            files_a: Lista de archivos del directorio A
            files_b: Lista de archivos del directorio B
            progress_callback: Función de callback para progreso
            
        Returns:
            Diccionario con resultados de comparación
        """
        print(f"🔍 Starting Matrix comparison for session {session_id}")
        print(f"📊 Files A: {len(files_a):,}, Files B: {len(files_b):,}")
        
        self.cancel_requested = False
        self.stats['start_time'] = time.time()
        self.stats['comparisons_made'] = 0
        self.stats['duplicates_found'] = 0
        
        try:
            # Fase 1: Crear índices optimizados (5-15%)
            if progress_callback:
                progress_callback("Creating optimized indices...", 5)
            
            files_a_dict = self._create_file_index(files_a)
            files_b_dict = self._create_file_index(files_b)
            
            if self.cancel_requested:
                return None
            
            # Fase 2: Análisis de relaciones de archivos (15-35%)
            if progress_callback:
                progress_callback("Analyzing file relationships...", 15)
            
            common_paths, only_a_paths, only_b_paths = self._analyze_file_relationships(
                files_a_dict, files_b_dict
            )
            
            print(f"📊 Common: {len(common_paths):,}, Only A: {len(only_a_paths):,}, Only B: {len(only_b_paths):,}")
            
            if self.cancel_requested:
                return None
            
            # Fase 3: Comparación detallada de archivos comunes (35-65%)
            if progress_callback:
                progress_callback("Comparing common files...", 35)
            
            self._compare_common_files_optimized(common_paths, files_a_dict, files_b_dict, progress_callback)
            
            if self.cancel_requested:
                return None
            
            # Fase 4: Procesar archivos únicos (65-75%)
            if progress_callback:
                progress_callback("Processing unique files...", 65)
            
            self.comparison_results['only_in_a'] = [files_a_dict[path] for path in only_a_paths]
            self.comparison_results['only_in_b'] = [files_b_dict[path] for path in only_b_paths]
            
            # Fase 5: Detección de duplicados de imágenes (75-90%)
            if self.config.scanning.detect_duplicates and PILLOW_AVAILABLE:
                if progress_callback:
                    progress_callback("Detecting image duplicates...", 75)
                
                self._detect_image_duplicates_optimized(files_a, files_b, progress_callback)
            
            if self.cancel_requested:
                return None
            
            # Fase 6: Generar estadísticas (90-100%)
            if progress_callback:
                progress_callback("Generating statistics...", 90)
            
            self._generate_comprehensive_statistics()
            
            if progress_callback:
                progress_callback("Comparison completed", 100)
            
            elapsed = time.time() - self.stats['start_time']
            self.stats['processing_time'] = elapsed
            
            print(f"✅ Matrix comparison completed in {elapsed:.2f}s")
            print(f"📊 Comparisons made: {self.stats['comparisons_made']:,}")
            print(f"🖼️ Duplicates found: {self.stats['duplicates_found']:,}")
            
            return self.comparison_results
            
        except Exception as e:
            print(f"🔴 Critical error during comparison: {e}")
            return None
    
    def _create_file_index(self, files: List[Dict[str, Any]]) -> Dict[str, Dict[str, Any]]:
        """Crear índice optimizado de archivos"""
        index = {}
        for file_info in files:
            rel_path = file_info.get('rel_path', '')
            index[rel_path] = file_info
        return index
    
    def _analyze_file_relationships(self, files_a_dict: Dict[str, Dict[str, Any]], 
                                   files_b_dict: Dict[str, Dict[str, Any]]) -> tuple:
        """Analizar relaciones entre archivos de forma optimizada"""
        paths_a = set(files_a_dict.keys())
        paths_b = set(files_b_dict.keys())
        
        common_paths = paths_a & paths_b
        only_a_paths = paths_a - paths_b
        only_b_paths = paths_b - paths_a
        
        return common_paths, only_a_paths, only_b_paths
    
    def _compare_common_files_optimized(self, common_paths: set, 
                                       files_a_dict: Dict[str, Dict[str, Any]], 
                                       files_b_dict: Dict[str, Dict[str, Any]],
                                       progress_callback: Optional[Callable] = None):
        """Comparar archivos comunes de forma ultra optimizada"""
        common_files = []
        different_files = []
        
        total_common = len(common_paths)
        batch_size = max(100, total_common // 100)  # Batches adaptativos
        
        common_paths_list = list(common_paths)
        
        with ThreadPoolExecutor(max_workers=self.config.performance.max_workers) as executor:
            # Procesar en batches para optimizar memoria y progreso
            for i in range(0, total_common, batch_size):
                if self.cancel_requested:
                    break
                
                batch = common_paths_list[i:i + batch_size]
                
                # Actualizar progreso
                if progress_callback:
                    progress = 35 + (i / total_common) * 30  # 35-65%
                    progress_callback(f"Comparing batch {i//batch_size + 1}/{(total_common-1)//batch_size + 1}", progress)
                
                # Crear futures para el batch
                future_to_path = {
                    executor.submit(self._compare_file_pair, path, files_a_dict[path], files_b_dict[path]): path
                    for path in batch
                }
                
                # Procesar resultados del batch
                for future in as_completed(future_to_path, timeout=self.config.performance.timeout_seconds):
                    if self.cancel_requested:
                        break
                    
                    try:
                        result = future.result(timeout=5)
                        if result:
                            if result['is_identical']:
                                common_files.append(result)
                            else:
                                different_files.append(result)
                            
                            self.stats['comparisons_made'] += 1
                            
                    except Exception as e:
                        path = future_to_path[future]
                        print(f"⚠️ Error comparing {path}: {str(e)[:100]}")
        
        self.comparison_results['common_files'] = common_files
        self.comparison_results['different_files'] = different_files
    
    def _compare_file_pair(self, path: str, file_a: Dict[str, Any], 
                          file_b: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Comparar un par de archivos de forma optimizada"""
        try:
            # Comparación rápida por tamaño
            if file_a['size'] != file_b['size']:
                return {
                    'file_a': file_a,
                    'file_b': file_b,
                    'is_identical': False,
                    'differences': self._analyze_differences_detailed(file_a, file_b),
                    'similarity': self._calculate_similarity_score(file_a, file_b)
                }
            
            # Comparación por checksum si está disponible
            if (self.config.scanning.verify_checksums and 
                'checksum' in file_a and 'checksum' in file_b and
                file_a['checksum'] and file_b['checksum']):
                
                is_identical = file_a['checksum'] == file_b['checksum']
                
                return {
                    'file_a': file_a,
                    'file_b': file_b,
                    'is_identical': is_identical,
                    'differences': {} if is_identical else self._analyze_differences_detailed(file_a, file_b),
                    'similarity': 1.0 if is_identical else self._calculate_similarity_score(file_a, file_b)
                }
            
            # Comparación por fecha de modificación
            is_identical = file_a['modified'] == file_b['modified']
            
            return {
                'file_a': file_a,
                'file_b': file_b,
                'is_identical': is_identical,
                'differences': {} if is_identical else self._analyze_differences_detailed(file_a, file_b),
                'similarity': 1.0 if is_identical else self._calculate_similarity_score(file_a, file_b)
            }
            
        except Exception as e:
            print(f"⚠️ Error comparing file pair {path}: {e}")
            return None
    
    def _analyze_differences_detailed(self, file_a: Dict[str, Any], 
                                    file_b: Dict[str, Any]) -> Dict[str, Any]:
        """Analizar diferencias detalladas entre archivos"""
        differences = {
            'types': [],
            'details': {},
            'severity': 'low'
        }
        
        # Comparar tamaño
        if file_a['size'] != file_b['size']:
            differences['types'].append('Size')
            differences['details']['size_a'] = file_a['size_formatted']
            differences['details']['size_b'] = file_b['size_formatted']
            differences['details']['size_diff'] = abs(file_a['size'] - file_b['size'])
            differences['severity'] = 'high'
        
        # Comparar fecha de modificación
        if file_a['modified'] != file_b['modified']:
            differences['types'].append('Modified')
            differences['details']['modified_a'] = file_a['modified_str']
            differences['details']['modified_b'] = file_b['modified_str']
            if differences['severity'] == 'low':
                differences['severity'] = 'medium'
        
        # Comparar checksum si está disponible
        if (self.config.scanning.verify_checksums and 
            'checksum' in file_a and 'checksum' in file_b and
            file_a['checksum'] and file_b['checksum']):
            if file_a['checksum'] != file_b['checksum']:
                differences['types'].append('Content')
                differences['details']['checksum_a'] = file_a['checksum'][:16] + '...'
                differences['details']['checksum_b'] = file_b['checksum'][:16] + '...'
                differences['severity'] = 'critical'
        
        return differences
    
    def _calculate_similarity_score(self, file_a: Dict[str, Any], 
                                   file_b: Dict[str, Any]) -> float:
        """Calcular puntuación de similitud avanzada"""
        similarity = 1.0
        
        # Factor de tamaño
        if file_a['size'] != file_b['size']:
            if max(file_a['size'], file_b['size']) > 0:
                size_diff = abs(file_a['size'] - file_b['size'])
                max_size = max(file_a['size'], file_b['size'])
                size_similarity = 1.0 - (size_diff / max_size)
                similarity *= max(0.0, size_similarity)
            else:
                similarity *= 0.5
        
        # Factor de fecha
        if file_a['modified'] != file_b['modified']:
            similarity *= 0.9
        
        # Factor de checksum
        if (self.config.scanning.verify_checksums and 
            'checksum' in file_a and 'checksum' in file_b and
            file_a['checksum'] and file_b['checksum']):
            if file_a['checksum'] != file_b['checksum']:
                similarity *= 0.3  # Contenido diferente es muy significativo
        
        # Factor de nombre (bonus)
        if file_a['name'] == file_b['name']:
            similarity = min(1.0, similarity * 1.1)
        
        return max(0.0, min(1.0, similarity))
    
    def _detect_image_duplicates_optimized(self, files_a: List[Dict[str, Any]], 
                                          files_b: List[Dict[str, Any]],
                                          progress_callback: Optional[Callable] = None):
        """Detectar duplicados de imágenes de forma ultra optimizada"""
        if not PILLOW_AVAILABLE:
            print("⚠️ PIL not available - skipping image duplicate detection")
            return
        
        # Filtrar solo imágenes
        images_a = [f for f in files_a if f.get('is_image', False)]
        images_b = [f for f in files_b if f.get('is_image', False)]
        
        if not images_a or not images_b:
            print("📷 No images found for duplicate detection")
            return
        
        print(f"🖼️ Analyzing {len(images_a):,} images in A vs {len(images_b):,} images in B")
        
        duplicates = []
        group_id = 1
        
        # Crear índices por tamaño para optimización
        images_b_by_size = defaultdict(list)
        for img in images_b:
            images_b_by_size[img['size']].append(img)
        
        # Crear índices por nombre para optimización adicional
        images_b_by_name = defaultdict(list)
        for img in images_b:
            images_b_by_name[img['name']].append(img)
        
        total_comparisons = len(images_a)
        
        with ThreadPoolExecutor(max_workers=min(8, self.config.performance.max_workers)) as executor:
            # Procesar imágenes en batches
            batch_size = max(10, total_comparisons // 50)
            
            for i in range(0, total_comparisons, batch_size):
                if self.cancel_requested:
                    break
                
                batch = images_a[i:i + batch_size]
                
                # Actualizar progreso
                if progress_callback:
                    progress = 75 + (i / total_comparisons) * 15  # 75-90%
                    progress_callback(f"Analyzing image batch {i//batch_size + 1}", progress)
                
                # Crear futures para el batch
                futures = []
                for img_a in batch:
                    future = executor.submit(
                        self._find_image_duplicates_for_image, 
                        img_a, images_b_by_size, images_b_by_name
                    )
                    futures.append((future, img_a))
                
                # Procesar resultados del batch
                for future, img_a in futures:
                    if self.cancel_requested:
                        break
                    
                    try:
                        matches = future.result(timeout=10)
                        for match in matches:
                            duplicates.append({
                                'group_id': group_id,
                                'image_a': img_a,
                                'image_b': match['image'],
                                'similarity': match['similarity'],
                                'similarity_percent': f"{match['similarity'] * 100:.1f}%",
                                'match_type': match['type']
                            })
                            group_id += 1
                            self.stats['duplicates_found'] += 1
                            
                    except Exception as e:
                        print(f"⚠️ Error analyzing image {img_a.get('name', 'unknown')}: {str(e)[:100]}")
        
        self.comparison_results['image_duplicates'] = duplicates
        print(f"✅ Found {len(duplicates):,} image duplicates")
    
    def _find_image_duplicates_for_image(self, img_a: Dict[str, Any], 
                                        images_b_by_size: Dict[int, List[Dict[str, Any]]], 
                                        images_b_by_name: Dict[str, List[Dict[str, Any]]]) -> List[Dict[str, Any]]:
        """Encontrar duplicados para una imagen específica"""
        matches = []
        
        # Búsqueda por nombre exacto (prioridad alta)
        name_matches = images_b_by_name.get(img_a['name'], [])
        for img_b in name_matches:
            similarity = self._calculate_image_similarity_advanced(img_a, img_b)
            if similarity > 0.8:
                matches.append({
                    'image': img_b,
                    'similarity': similarity,
                    'type': 'name_match'
                })
        
        # Búsqueda por tamaño exacto (si no hay matches por nombre)
        if not matches:
            size_matches = images_b_by_size.get(img_a['size'], [])
            for img_b in size_matches:
                if img_b['name'] != img_a['name']:  # Evitar duplicar matches por nombre
                    similarity = self._calculate_image_similarity_advanced(img_a, img_b)
                    if similarity > 0.8:
                        matches.append({
                            'image': img_b,
                            'similarity': similarity,
                            'type': 'size_match'
                        })
        
        return matches
    
    def _calculate_image_similarity_advanced(self, img_a: Dict[str, Any], 
                                           img_b: Dict[str, Any]) -> float:
        """Calcular similitud avanzada entre imágenes"""
        similarity = 0.0
        
        # Factor de nombre (40% del peso)
        if img_a['name'] == img_b['name']:
            similarity += 0.4
        elif img_a['name'].lower() == img_b['name'].lower():
            similarity += 0.35
        
        # Factor de tamaño (30% del peso)
        if img_a['size'] == img_b['size']:
            similarity += 0.3
        elif abs(img_a['size'] - img_b['size']) < 1024:  # Diferencia < 1KB
            similarity += 0.25
        elif abs(img_a['size'] - img_b['size']) < 10240:  # Diferencia < 10KB
            similarity += 0.15
        
        # Factor de checksum (30% del peso)
        if (self.config.scanning.verify_checksums and 
            'checksum' in img_a and 'checksum' in img_b and
            img_a['checksum'] and img_b['checksum']):
            if img_a['checksum'] == img_b['checksum']:
                similarity += 0.3
        else:
            # Si no hay checksum, usar fecha de modificación
            if img_a['modified'] == img_b['modified']:
                similarity += 0.2
            elif abs((img_a['modified'] - img_b['modified']).total_seconds()) < 60:
                similarity += 0.15
        
        return min(1.0, similarity)
    
    def _generate_comprehensive_statistics(self):
        """Generar estadísticas comprehensivas"""
        results = self.comparison_results
        
        # Estadísticas básicas
        stats = {
            'total_common': len(results['common_files']),
            'total_different': len(results['different_files']),
            'total_only_a': len(results['only_in_a']),
            'total_only_b': len(results['only_in_b']),
            'total_duplicates': len(results['image_duplicates']),
            'comparisons_made': self.stats['comparisons_made'],
            'duplicates_found': self.stats['duplicates_found'],
            'processing_time': self.stats['processing_time']
        }
        
        # Distribución de similitudes
        stats['similarity_distribution'] = self._calculate_similarity_distribution()
        
        # Análisis de tipos de archivo
        stats['file_type_analysis'] = self._analyze_file_types_comprehensive()
        
        # Métricas de rendimiento
        if self.stats['processing_time'] > 0:
            stats['comparisons_per_second'] = self.stats['comparisons_made'] / self.stats['processing_time']
            stats['files_per_second'] = (stats['total_common'] + stats['total_different']) / self.stats['processing_time']
        
        results['stats'] = stats
    
    def _calculate_similarity_distribution(self) -> Dict[str, float]:
        """Calcular distribución de similitudes"""
        similarities = []
        
        # Archivos idénticos
        similarities.extend([1.0] * len(self.comparison_results['common_files']))
        
        # Archivos diferentes
        for comp in self.comparison_results['different_files']:
            similarities.append(comp.get('similarity', 0.0))
        
        if not similarities:
            return {'average': 0.0, 'min': 0.0, 'max': 0.0, 'count': 0}
        
        return {
            'average': sum(similarities) / len(similarities),
            'min': min(similarities),
            'max': max(similarities),
            'count': len(similarities)
        }
    
    def _analyze_file_types_comprehensive(self) -> Dict[str, Dict[str, Any]]:
        """Analizar tipos de archivos de forma comprehensiva"""
        type_stats = defaultdict(lambda: {'count': 0, 'total_size': 0})
        
        # Recopilar todos los archivos
        all_files = []
        all_files.extend([comp['file_a'] for comp in self.comparison_results['common_files']])
        all_files.extend([comp['file_a'] for comp in self.comparison_results['different_files']])
        all_files.extend(self.comparison_results['only_in_a'])
        all_files.extend(self.comparison_results['only_in_b'])
        
        for file_info in all_files:
            ext = file_info.get('extension', 'no_extension')
            type_stats[ext]['count'] += 1
            type_stats[ext]['total_size'] += file_info.get('size', 0)
        
        return dict(type_stats)
    
    def cancel_comparison(self):
        """Cancelar comparación en progreso"""
        self.cancel_requested = True
        print("🛑 Comparison cancellation requested")

if __name__ == "__main__":
    # Test del comparador
    try:
        from config.settings import get_config
    except ImportError:
        import sys
        from pathlib import Path
        sys.path.insert(0, str(Path(__file__).parent.parent))
        from config.settings import get_config

    config = get_config()
    comparator = MatrixComparator(config)
    
    print("🔮 Testing Matrix Comparator...")
    
    # Test con datos de ejemplo
    test_files_a = [
        {'rel_path': 'test1.txt', 'name': 'test1.txt', 'size': 1024, 'modified': '2024-01-01', 'checksum': 'abc123'},
        {'rel_path': 'test2.jpg', 'name': 'test2.jpg', 'size': 2048, 'modified': '2024-01-02', 'is_image': True}
    ]
    
    test_files_b = [
        {'rel_path': 'test1.txt', 'name': 'test1.txt', 'size': 1024, 'modified': '2024-01-01', 'checksum': 'abc123'},
        {'rel_path': 'test3.txt', 'name': 'test3.txt', 'size': 512, 'modified': '2024-01-03', 'checksum': 'def456'}
    ]
    
    results = comparator.compare_directories("test_session", test_files_a, test_files_b)
    
    if results:
        print(f"✅ Comparison completed")
        print(f"Common files: {len(results['common_files'])}")
        print(f"Different files: {len(results['different_files'])}")
        print(f"Only in A: {len(results['only_in_a'])}")
        print(f"Only in B: {len(results['only_in_b'])}")
    
    print("\n✅ Comparator test completed")
