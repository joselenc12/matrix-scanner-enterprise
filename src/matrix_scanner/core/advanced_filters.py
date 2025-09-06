"""
🔮 Matrix Scanner Enterprise - Advanced Filters
Desarrollado por JoseL Enc. JoseTusabe
Email: dev@soloylibre.com

Sistema de filtros avanzados para comparación de archivos
"""

import re
from datetime import datetime, timedelta
from pathlib import Path
from typing import List, Dict, Any, Callable, Optional

class MatrixAdvancedFilters:
    """Sistema de filtros avanzados Matrix Enterprise"""
    
    def __init__(self, config):
        self.config = config
        
        # Filtros predefinidos
        self.predefined_filters = {
            'images_only': {
                'name': 'Images Only',
                'description': 'Show only image files',
                'extensions': {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.webp', '.svg'}
            },
            'videos_only': {
                'name': 'Videos Only', 
                'description': 'Show only video files',
                'extensions': {'.mp4', '.avi', '.mkv', '.mov', '.wmv', '.flv', '.webm', '.m4v'}
            },
            'documents_only': {
                'name': 'Documents Only',
                'description': 'Show only document files',
                'extensions': {'.pdf', '.doc', '.docx', '.xls', '.xlsx', '.ppt', '.pptx', '.txt', '.rtf'}
            },
            'large_files': {
                'name': 'Large Files (>100MB)',
                'description': 'Show files larger than 100MB',
                'size_min': 100 * 1024 * 1024
            },
            'recent_files': {
                'name': 'Recent Files (Last 30 days)',
                'description': 'Show files modified in the last 30 days',
                'date_range': 30
            },
            'duplicates_only': {
                'name': 'Duplicates Only',
                'description': 'Show only files that have duplicates',
                'has_duplicates': True
            }
        }
        
        print("✅ Advanced Filters initialized")
    
    def create_filter_criteria(self, filter_config: Dict[str, Any]) -> Dict[str, Any]:
        """Crear criterios de filtro basados en configuración"""
        criteria = {
            'extensions': set(),
            'size_min': None,
            'size_max': None,
            'date_min': None,
            'date_max': None,
            'name_pattern': None,
            'path_pattern': None,
            'has_duplicates': None,
            'similarity_min': None,
            'similarity_max': None,
            'file_types': set(),
            'exclude_extensions': set(),
            'exclude_patterns': [],
            'custom_filters': []
        }
        
        # Aplicar filtros predefinidos
        if 'predefined' in filter_config:
            for filter_name in filter_config['predefined']:
                if filter_name in self.predefined_filters:
                    self._apply_predefined_filter(criteria, filter_name)
        
        # Aplicar filtros personalizados
        if 'custom' in filter_config:
            self._apply_custom_filters(criteria, filter_config['custom'])
        
        return criteria
    
    def _apply_predefined_filter(self, criteria: Dict[str, Any], filter_name: str):
        """Aplicar filtro predefinido"""
        filter_def = self.predefined_filters[filter_name]
        
        if 'extensions' in filter_def:
            criteria['extensions'].update(filter_def['extensions'])
        
        if 'size_min' in filter_def:
            criteria['size_min'] = filter_def['size_min']
        
        if 'size_max' in filter_def:
            criteria['size_max'] = filter_def['size_max']
        
        if 'date_range' in filter_def:
            criteria['date_min'] = datetime.now() - timedelta(days=filter_def['date_range'])
        
        if 'has_duplicates' in filter_def:
            criteria['has_duplicates'] = filter_def['has_duplicates']
    
    def _apply_custom_filters(self, criteria: Dict[str, Any], custom_config: Dict[str, Any]):
        """Aplicar filtros personalizados"""
        # Filtros de extensión
        if 'include_extensions' in custom_config:
            criteria['extensions'].update(custom_config['include_extensions'])
        
        if 'exclude_extensions' in custom_config:
            criteria['exclude_extensions'].update(custom_config['exclude_extensions'])
        
        # Filtros de tamaño
        if 'size_min_mb' in custom_config:
            criteria['size_min'] = custom_config['size_min_mb'] * 1024 * 1024
        
        if 'size_max_mb' in custom_config:
            criteria['size_max'] = custom_config['size_max_mb'] * 1024 * 1024
        
        # Filtros de fecha
        if 'date_min' in custom_config:
            criteria['date_min'] = custom_config['date_min']
        
        if 'date_max' in custom_config:
            criteria['date_max'] = custom_config['date_max']
        
        # Filtros de nombre y ruta
        if 'name_pattern' in custom_config:
            criteria['name_pattern'] = custom_config['name_pattern']
        
        if 'path_pattern' in custom_config:
            criteria['path_pattern'] = custom_config['path_pattern']
        
        # Filtros de similitud
        if 'similarity_min' in custom_config:
            criteria['similarity_min'] = custom_config['similarity_min']
        
        if 'similarity_max' in custom_config:
            criteria['similarity_max'] = custom_config['similarity_max']
        
        # Patrones de exclusión
        if 'exclude_patterns' in custom_config:
            criteria['exclude_patterns'].extend(custom_config['exclude_patterns'])
    
    def apply_filters(self, files_list: List[Dict[str, Any]], 
                     criteria: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Aplicar filtros a lista de archivos"""
        filtered_files = []
        
        for file_info in files_list:
            if self._file_matches_criteria(file_info, criteria):
                filtered_files.append(file_info)
        
        return filtered_files
    
    def _file_matches_criteria(self, file_info: Dict[str, Any], 
                              criteria: Dict[str, Any]) -> bool:
        """Verificar si archivo cumple criterios de filtro"""
        try:
            # Filtro de extensiones (incluir)
            if criteria['extensions']:
                file_ext = file_info.get('extension', '').lower()
                if file_ext not in criteria['extensions']:
                    return False
            
            # Filtro de extensiones (excluir)
            if criteria['exclude_extensions']:
                file_ext = file_info.get('extension', '').lower()
                if file_ext in criteria['exclude_extensions']:
                    return False
            
            # Filtro de tamaño mínimo
            if criteria['size_min'] is not None:
                if file_info.get('size', 0) < criteria['size_min']:
                    return False
            
            # Filtro de tamaño máximo
            if criteria['size_max'] is not None:
                if file_info.get('size', 0) > criteria['size_max']:
                    return False
            
            # Filtro de fecha mínima
            if criteria['date_min'] is not None:
                file_date = file_info.get('modified')
                if isinstance(file_date, str):
                    try:
                        file_date = datetime.fromisoformat(file_date)
                    except:
                        return False
                
                if file_date < criteria['date_min']:
                    return False
            
            # Filtro de fecha máxima
            if criteria['date_max'] is not None:
                file_date = file_info.get('modified')
                if isinstance(file_date, str):
                    try:
                        file_date = datetime.fromisoformat(file_date)
                    except:
                        return False
                
                if file_date > criteria['date_max']:
                    return False
            
            # Filtro de patrón de nombre
            if criteria['name_pattern']:
                file_name = file_info.get('name', '')
                if not re.search(criteria['name_pattern'], file_name, re.IGNORECASE):
                    return False
            
            # Filtro de patrón de ruta
            if criteria['path_pattern']:
                file_path = file_info.get('rel_path', '')
                if not re.search(criteria['path_pattern'], file_path, re.IGNORECASE):
                    return False
            
            # Filtros de exclusión por patrón
            for exclude_pattern in criteria['exclude_patterns']:
                file_name = file_info.get('name', '')
                file_path = file_info.get('rel_path', '')
                
                if (re.search(exclude_pattern, file_name, re.IGNORECASE) or 
                    re.search(exclude_pattern, file_path, re.IGNORECASE)):
                    return False
            
            return True
            
        except Exception as e:
            print(f"⚠️ Error applying filter to file {file_info.get('name', 'unknown')}: {e}")
            return True  # En caso de error, incluir el archivo
    
    def apply_comparison_filters(self, comparison_results: Dict[str, Any], 
                               criteria: Dict[str, Any]) -> Dict[str, Any]:
        """Aplicar filtros a resultados de comparación"""
        filtered_results = {
            'common_files': [],
            'different_files': [],
            'only_in_a': [],
            'only_in_b': [],
            'image_duplicates': [],
            'stats': comparison_results.get('stats', {})
        }
        
        # Filtrar archivos comunes
        if 'common_files' in comparison_results:
            for item in comparison_results['common_files']:
                file_a = item.get('file_a', {})
                if self._file_matches_criteria(file_a, criteria):
                    # Aplicar filtros de similitud si aplica
                    if self._similarity_matches_criteria(item, criteria):
                        filtered_results['common_files'].append(item)
        
        # Filtrar archivos diferentes
        if 'different_files' in comparison_results:
            for item in comparison_results['different_files']:
                file_a = item.get('file_a', {})
                if self._file_matches_criteria(file_a, criteria):
                    if self._similarity_matches_criteria(item, criteria):
                        filtered_results['different_files'].append(item)
        
        # Filtrar archivos solo en A
        if 'only_in_a' in comparison_results:
            filtered_results['only_in_a'] = self.apply_filters(
                comparison_results['only_in_a'], criteria
            )
        
        # Filtrar archivos solo en B
        if 'only_in_b' in comparison_results:
            filtered_results['only_in_b'] = self.apply_filters(
                comparison_results['only_in_b'], criteria
            )
        
        # Filtrar duplicados de imágenes
        if 'image_duplicates' in comparison_results:
            for item in comparison_results['image_duplicates']:
                image_a = item.get('image_a', {})
                if self._file_matches_criteria(image_a, criteria):
                    if self._similarity_matches_criteria(item, criteria):
                        filtered_results['image_duplicates'].append(item)
        
        # Actualizar estadísticas
        filtered_results['stats'] = self._calculate_filtered_stats(filtered_results)
        
        return filtered_results
    
    def _similarity_matches_criteria(self, item: Dict[str, Any], 
                                   criteria: Dict[str, Any]) -> bool:
        """Verificar si similitud cumple criterios"""
        similarity = item.get('similarity', 1.0)
        
        # Filtro de similitud mínima
        if criteria['similarity_min'] is not None:
            if similarity < criteria['similarity_min']:
                return False
        
        # Filtro de similitud máxima
        if criteria['similarity_max'] is not None:
            if similarity > criteria['similarity_max']:
                return False
        
        return True
    
    def _calculate_filtered_stats(self, filtered_results: Dict[str, Any]) -> Dict[str, Any]:
        """Calcular estadísticas de resultados filtrados"""
        stats = {
            'total_common': len(filtered_results['common_files']),
            'total_different': len(filtered_results['different_files']),
            'total_only_a': len(filtered_results['only_in_a']),
            'total_only_b': len(filtered_results['only_in_b']),
            'total_duplicates': len(filtered_results['image_duplicates']),
            'filtered': True
        }
        
        # Análisis de tipos de archivo filtrados
        all_files = []
        all_files.extend([item['file_a'] for item in filtered_results['common_files']])
        all_files.extend([item['file_a'] for item in filtered_results['different_files']])
        all_files.extend(filtered_results['only_in_a'])
        all_files.extend(filtered_results['only_in_b'])
        
        # Contar por extensión
        extension_counts = {}
        total_size = 0
        
        for file_info in all_files:
            ext = file_info.get('extension', 'no_extension')
            extension_counts[ext] = extension_counts.get(ext, 0) + 1
            total_size += file_info.get('size', 0)
        
        stats['extension_counts'] = extension_counts
        stats['total_size'] = total_size
        stats['total_files'] = len(all_files)
        
        return stats
    
    def get_available_filters(self) -> Dict[str, Any]:
        """Obtener filtros disponibles"""
        return {
            'predefined': self.predefined_filters,
            'custom_options': {
                'extensions': {
                    'description': 'Filter by file extensions',
                    'type': 'list',
                    'examples': ['.jpg', '.pdf', '.mp4']
                },
                'size_range': {
                    'description': 'Filter by file size (MB)',
                    'type': 'range',
                    'min': 0,
                    'max': 10000
                },
                'date_range': {
                    'description': 'Filter by modification date',
                    'type': 'date_range'
                },
                'name_pattern': {
                    'description': 'Filter by filename pattern (regex)',
                    'type': 'regex',
                    'examples': ['.*backup.*', '^IMG_.*', '.*\\.tmp$']
                },
                'similarity_range': {
                    'description': 'Filter by similarity percentage',
                    'type': 'range',
                    'min': 0.0,
                    'max': 1.0
                }
            }
        }
    
    def create_smart_filters(self, comparison_results: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Crear filtros inteligentes basados en resultados"""
        smart_filters = []
        
        # Analizar tipos de archivo más comunes
        all_files = []
        all_files.extend([item['file_a'] for item in comparison_results.get('common_files', [])])
        all_files.extend([item['file_a'] for item in comparison_results.get('different_files', [])])
        all_files.extend(comparison_results.get('only_in_a', []))
        all_files.extend(comparison_results.get('only_in_b', []))
        
        # Contar extensiones
        extension_counts = {}
        for file_info in all_files:
            ext = file_info.get('extension', '')
            if ext:
                extension_counts[ext] = extension_counts.get(ext, 0) + 1
        
        # Crear filtros para extensiones más comunes
        sorted_extensions = sorted(extension_counts.items(), key=lambda x: x[1], reverse=True)
        
        for ext, count in sorted_extensions[:5]:  # Top 5 extensiones
            if count > 10:  # Solo si hay suficientes archivos
                smart_filters.append({
                    'name': f'{ext.upper()} Files Only',
                    'description': f'Show only {ext} files ({count:,} found)',
                    'criteria': {'extensions': {ext}},
                    'count': count
                })
        
        # Filtro para archivos grandes
        large_files = [f for f in all_files if f.get('size', 0) > 50 * 1024 * 1024]
        if large_files:
            smart_filters.append({
                'name': 'Large Files (>50MB)',
                'description': f'Show files larger than 50MB ({len(large_files):,} found)',
                'criteria': {'size_min': 50 * 1024 * 1024},
                'count': len(large_files)
            })
        
        # Filtro para duplicados si existen
        duplicates = comparison_results.get('image_duplicates', [])
        if duplicates:
            smart_filters.append({
                'name': 'Image Duplicates',
                'description': f'Show only image duplicates ({len(duplicates):,} found)',
                'criteria': {'has_duplicates': True},
                'count': len(duplicates)
            })
        
        return smart_filters

if __name__ == "__main__":
    # Test del sistema de filtros
    print("🔮 Testing Matrix Advanced Filters...")
    
    class MockConfig:
        pass
    
    config = MockConfig()
    filters = MatrixAdvancedFilters(config)
    
    # Test filtros predefinidos
    print(f"Predefined filters: {len(filters.predefined_filters)}")
    
    # Test criterios
    filter_config = {
        'predefined': ['images_only', 'large_files'],
        'custom': {
            'size_min_mb': 10,
            'name_pattern': '.*test.*'
        }
    }
    
    criteria = filters.create_filter_criteria(filter_config)
    print(f"Created criteria: {len(criteria)} options")
    
    # Test archivo de ejemplo
    test_file = {
        'name': 'test_image.jpg',
        'extension': '.jpg',
        'size': 15 * 1024 * 1024,  # 15MB
        'modified': datetime.now()
    }
    
    matches = filters._file_matches_criteria(test_file, criteria)
    print(f"Test file matches: {matches}")
    
    print("\n✅ Advanced filters test completed")
