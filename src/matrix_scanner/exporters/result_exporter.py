"""
🔮 Matrix Scanner Enterprise - Result Exporter
Desarrollado por JoseL Enc. JoseTusabe
Email: dev@soloylibre.com

Exportador de resultados en múltiples formatos
"""

import json
import csv
import html
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, Optional

class MatrixResultExporter:
    """Exportador de resultados Matrix Enterprise"""
    
    def __init__(self, config):
        self.config = config
        self.export_dir = config.get_work_directory() / "exports"
        self.export_dir.mkdir(exist_ok=True)
    
    def export_results(self, session_id: str, results: Dict[str, Any], 
                      format_type: str = 'json') -> Optional[str]:
        """
        Exportar resultados en el formato especificado
        
        Args:
            session_id: ID de la sesión
            results: Resultados de comparación
            format_type: Formato de exportación ('json', 'csv', 'html')
            
        Returns:
            Ruta del archivo exportado o None si hay error
        """
        try:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            
            if format_type.lower() == 'json':
                return self._export_json(session_id, results, timestamp)
            elif format_type.lower() == 'csv':
                return self._export_csv(session_id, results, timestamp)
            elif format_type.lower() == 'html':
                return self._export_html(session_id, results, timestamp)
            else:
                print(f"⚠️ Unsupported export format: {format_type}")
                return None
                
        except Exception as e:
            print(f"🔴 Error exporting results: {e}")
            return None
    
    def _export_json(self, session_id: str, results: Dict[str, Any], timestamp: str) -> str:
        """Exportar resultados en formato JSON"""
        filename = f"matrix_scan_{session_id}_{timestamp}.json"
        filepath = self.export_dir / filename
        
        # Preparar datos para JSON
        export_data = {
            'metadata': {
                'session_id': session_id,
                'export_timestamp': datetime.now().isoformat(),
                'export_format': 'json',
                'exporter_version': '1.0.0',
                'application': 'Matrix Scanner Enterprise',
                'developer': 'JoseL Enc. JoseTusabe',
                'contact': 'dev@soloylibre.com'
            },
            'summary': {
                'total_common_files': len(results.get('common_files', [])),
                'total_different_files': len(results.get('different_files', [])),
                'total_only_in_a': len(results.get('only_in_a', [])),
                'total_only_in_b': len(results.get('only_in_b', [])),
                'total_image_duplicates': len(results.get('image_duplicates', [])),
                'statistics': results.get('stats', {})
            },
            'detailed_results': {
                'common_files': self._serialize_file_list(results.get('common_files', [])),
                'different_files': self._serialize_comparison_list(results.get('different_files', [])),
                'only_in_a': self._serialize_simple_file_list(results.get('only_in_a', [])),
                'only_in_b': self._serialize_simple_file_list(results.get('only_in_b', [])),
                'image_duplicates': self._serialize_duplicate_list(results.get('image_duplicates', []))
            }
        }
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(export_data, f, indent=2, ensure_ascii=False, default=str)
        
        print(f"📄 JSON export completed: {filepath}")
        return str(filepath)
    
    def _export_csv(self, session_id: str, results: Dict[str, Any], timestamp: str) -> str:
        """Exportar resultados en formato CSV"""
        filename = f"matrix_scan_{session_id}_{timestamp}.csv"
        filepath = self.export_dir / filename
        
        with open(filepath, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            
            # Header
            writer.writerow([
                'Category', 'File_A_Path', 'File_B_Path', 'File_A_Size', 'File_B_Size',
                'File_A_Modified', 'File_B_Modified', 'Status', 'Similarity_Score',
                'Differences', 'File_A_Checksum', 'File_B_Checksum'
            ])
            
            # Archivos comunes
            for item in results.get('common_files', []):
                file_a = item.get('file_a', {})
                file_b = item.get('file_b', {})
                writer.writerow([
                    'Common',
                    file_a.get('rel_path', ''),
                    file_b.get('rel_path', ''),
                    file_a.get('size', 0),
                    file_b.get('size', 0),
                    file_a.get('modified_str', ''),
                    file_b.get('modified_str', ''),
                    'Identical',
                    item.get('similarity', 1.0),
                    '',
                    file_a.get('checksum', ''),
                    file_b.get('checksum', '')
                ])
            
            # Archivos diferentes
            for item in results.get('different_files', []):
                file_a = item.get('file_a', {})
                file_b = item.get('file_b', {})
                differences = item.get('differences', {})
                writer.writerow([
                    'Different',
                    file_a.get('rel_path', ''),
                    file_b.get('rel_path', ''),
                    file_a.get('size', 0),
                    file_b.get('size', 0),
                    file_a.get('modified_str', ''),
                    file_b.get('modified_str', ''),
                    ', '.join(differences.get('types', [])),
                    item.get('similarity', 0.0),
                    str(differences.get('details', {})),
                    file_a.get('checksum', ''),
                    file_b.get('checksum', '')
                ])
            
            # Archivos solo en A
            for file_info in results.get('only_in_a', []):
                writer.writerow([
                    'Only_in_A',
                    file_info.get('rel_path', ''),
                    '',
                    file_info.get('size', 0),
                    '',
                    file_info.get('modified_str', ''),
                    '',
                    'Unique',
                    0.0,
                    'File only exists in directory A',
                    file_info.get('checksum', ''),
                    ''
                ])
            
            # Archivos solo en B
            for file_info in results.get('only_in_b', []):
                writer.writerow([
                    'Only_in_B',
                    '',
                    file_info.get('rel_path', ''),
                    '',
                    file_info.get('size', 0),
                    '',
                    file_info.get('modified_str', ''),
                    'Unique',
                    0.0,
                    'File only exists in directory B',
                    '',
                    file_info.get('checksum', '')
                ])
            
            # Duplicados de imágenes
            for item in results.get('image_duplicates', []):
                img_a = item.get('image_a', {})
                img_b = item.get('image_b', {})
                writer.writerow([
                    'Image_Duplicate',
                    img_a.get('rel_path', ''),
                    img_b.get('rel_path', ''),
                    img_a.get('size', 0),
                    img_b.get('size', 0),
                    img_a.get('modified_str', ''),
                    img_b.get('modified_str', ''),
                    f"Duplicate ({item.get('similarity_percent', 'N/A')})",
                    item.get('similarity', 0.0),
                    f"Image duplicate - Group {item.get('group_id', 0)}",
                    img_a.get('checksum', ''),
                    img_b.get('checksum', '')
                ])
        
        print(f"📊 CSV export completed: {filepath}")
        return str(filepath)
    
    def _export_html(self, session_id: str, results: Dict[str, Any], timestamp: str) -> str:
        """Exportar resultados en formato HTML"""
        filename = f"matrix_scan_{session_id}_{timestamp}.html"
        filepath = self.export_dir / filename
        
        stats = results.get('stats', {})
        
        html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Matrix Scanner Enterprise - Scan Results</title>
    <style>
        body {{
            font-family: 'Courier New', monospace;
            background-color: #000000;
            color: #00FF00;
            margin: 0;
            padding: 20px;
            line-height: 1.6;
        }}
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background-color: #001100;
            padding: 30px;
            border: 2px solid #00AA00;
            border-radius: 10px;
        }}
        .header {{
            text-align: center;
            border-bottom: 2px solid #00AA00;
            padding-bottom: 20px;
            margin-bottom: 30px;
        }}
        .title {{
            font-size: 2.5em;
            color: #00FF41;
            margin-bottom: 10px;
        }}
        .subtitle {{
            font-size: 1.2em;
            color: #008800;
        }}
        .section {{
            margin-bottom: 30px;
            padding: 20px;
            background-color: #002200;
            border: 1px solid #00AA00;
            border-radius: 5px;
        }}
        .section-title {{
            font-size: 1.5em;
            color: #00FF41;
            margin-bottom: 15px;
            border-bottom: 1px solid #00AA00;
            padding-bottom: 5px;
        }}
        .stats-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 15px;
            margin-bottom: 20px;
        }}
        .stat-item {{
            background-color: #003300;
            padding: 15px;
            border: 1px solid #00AA00;
            border-radius: 3px;
        }}
        .stat-label {{
            color: #008800;
            font-size: 0.9em;
        }}
        .stat-value {{
            color: #00FF41;
            font-size: 1.3em;
            font-weight: bold;
        }}
        .file-list {{
            max-height: 400px;
            overflow-y: auto;
            background-color: #000000;
            border: 1px solid #00AA00;
            padding: 10px;
        }}
        .file-item {{
            padding: 5px 0;
            border-bottom: 1px solid #003300;
        }}
        .file-path {{
            color: #00FF00;
        }}
        .file-details {{
            color: #008800;
            font-size: 0.9em;
            margin-left: 20px;
        }}
        .footer {{
            text-align: center;
            margin-top: 30px;
            padding-top: 20px;
            border-top: 2px solid #00AA00;
            color: #008800;
        }}
        .matrix-icon {{
            color: #00FF41;
            font-size: 1.2em;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <div class="title">🔮 MATRIX SCANNER ENTERPRISE</div>
            <div class="subtitle">Professional Directory Comparison Report</div>
            <div style="margin-top: 15px; color: #008800;">
                Session: {session_id}<br>
                Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
            </div>
        </div>

        <div class="section">
            <div class="section-title">📊 Scan Summary</div>
            <div class="stats-grid">
                <div class="stat-item">
                    <div class="stat-label">Common Files (Identical)</div>
                    <div class="stat-value">{stats.get('total_common', 0):,}</div>
                </div>
                <div class="stat-item">
                    <div class="stat-label">Different Files</div>
                    <div class="stat-value">{stats.get('total_different', 0):,}</div>
                </div>
                <div class="stat-item">
                    <div class="stat-label">Files Only in A</div>
                    <div class="stat-value">{stats.get('total_only_a', 0):,}</div>
                </div>
                <div class="stat-item">
                    <div class="stat-label">Files Only in B</div>
                    <div class="stat-value">{stats.get('total_only_b', 0):,}</div>
                </div>
                <div class="stat-item">
                    <div class="stat-label">Image Duplicates</div>
                    <div class="stat-value">{stats.get('total_duplicates', 0):,}</div>
                </div>
                <div class="stat-item">
                    <div class="stat-label">Processing Time</div>
                    <div class="stat-value">{stats.get('processing_time', 0):.2f}s</div>
                </div>
            </div>
        </div>

        <div class="section">
            <div class="section-title">🔍 Performance Metrics</div>
            <div class="stats-grid">
                <div class="stat-item">
                    <div class="stat-label">Comparisons Made</div>
                    <div class="stat-value">{stats.get('comparisons_made', 0):,}</div>
                </div>
                <div class="stat-item">
                    <div class="stat-label">Comparisons per Second</div>
                    <div class="stat-value">{stats.get('comparisons_per_second', 0):.1f}</div>
                </div>
                <div class="stat-item">
                    <div class="stat-label">Files per Second</div>
                    <div class="stat-value">{stats.get('files_per_second', 0):.1f}</div>
                </div>
                <div class="stat-item">
                    <div class="stat-label">Average Similarity</div>
                    <div class="stat-value">{stats.get('similarity_distribution', {}).get('average', 0)*100:.1f}%</div>
                </div>
            </div>
        </div>

        {self._generate_file_sections_html(results)}

        <div class="footer">
            <div>🔮 Matrix Scanner Enterprise v1.0.0</div>
            <div>Developed by JoseL Enc. JoseTusabe | dev@soloylibre.com</div>
            <div>Bronx, NY - Roots: San José de Ocoa, Dominican Republic</div>
        </div>
    </div>
</body>
</html>"""
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        print(f"🌐 HTML export completed: {filepath}")
        return str(filepath)
    
    def _generate_file_sections_html(self, results: Dict[str, Any]) -> str:
        """Generar secciones HTML para archivos"""
        sections = []
        
        # Archivos diferentes
        different_files = results.get('different_files', [])
        if different_files:
            section = f"""
        <div class="section">
            <div class="section-title">🔄 Different Files ({len(different_files):,})</div>
            <div class="file-list">
"""
            for i, item in enumerate(different_files[:100]):  # Limitar a 100 para HTML
                file_a = item.get('file_a', {})
                differences = item.get('differences', {})
                section += f"""
                <div class="file-item">
                    <div class="file-path">{html.escape(file_a.get('rel_path', ''))}</div>
                    <div class="file-details">
                        Differences: {', '.join(differences.get('types', []))} | 
                        Similarity: {item.get('similarity', 0)*100:.1f}%
                    </div>
                </div>"""
            
            if len(different_files) > 100:
                section += f"<div class='file-item'>... and {len(different_files) - 100:,} more files</div>"
            
            section += """
            </div>
        </div>"""
            sections.append(section)
        
        # Duplicados de imágenes
        duplicates = results.get('image_duplicates', [])
        if duplicates:
            section = f"""
        <div class="section">
            <div class="section-title">🖼️ Image Duplicates ({len(duplicates):,})</div>
            <div class="file-list">
"""
            for i, item in enumerate(duplicates[:50]):  # Limitar a 50 para HTML
                img_a = item.get('image_a', {})
                img_b = item.get('image_b', {})
                section += f"""
                <div class="file-item">
                    <div class="file-path">
                        {html.escape(img_a.get('name', ''))} ↔ {html.escape(img_b.get('name', ''))}
                    </div>
                    <div class="file-details">
                        Similarity: {item.get('similarity_percent', 'N/A')} | 
                        Group: {item.get('group_id', 0)}
                    </div>
                </div>"""
            
            if len(duplicates) > 50:
                section += f"<div class='file-item'>... and {len(duplicates) - 50:,} more duplicates</div>"
            
            section += """
            </div>
        </div>"""
            sections.append(section)
        
        return ''.join(sections)
    
    def _serialize_file_list(self, file_list):
        """Serializar lista de archivos para JSON"""
        return [
            {
                'file_a': self._serialize_file_info(item.get('file_a', {})),
                'file_b': self._serialize_file_info(item.get('file_b', {})),
                'is_identical': item.get('is_identical', True),
                'similarity': item.get('similarity', 1.0)
            }
            for item in file_list
        ]
    
    def _serialize_comparison_list(self, comparison_list):
        """Serializar lista de comparaciones para JSON"""
        return [
            {
                'file_a': self._serialize_file_info(item.get('file_a', {})),
                'file_b': self._serialize_file_info(item.get('file_b', {})),
                'differences': item.get('differences', {}),
                'similarity': item.get('similarity', 0.0)
            }
            for item in comparison_list
        ]
    
    def _serialize_simple_file_list(self, file_list):
        """Serializar lista simple de archivos para JSON"""
        return [self._serialize_file_info(file_info) for file_info in file_list]
    
    def _serialize_duplicate_list(self, duplicate_list):
        """Serializar lista de duplicados para JSON"""
        return [
            {
                'group_id': item.get('group_id', 0),
                'image_a': self._serialize_file_info(item.get('image_a', {})),
                'image_b': self._serialize_file_info(item.get('image_b', {})),
                'similarity': item.get('similarity', 0.0),
                'similarity_percent': item.get('similarity_percent', '0%'),
                'match_type': item.get('match_type', 'unknown')
            }
            for item in duplicate_list
        ]
    
    def _serialize_file_info(self, file_info):
        """Serializar información de archivo para JSON"""
        return {
            'name': file_info.get('name', ''),
            'relative_path': file_info.get('rel_path', ''),
            'full_path': file_info.get('full_path', ''),
            'size': file_info.get('size', 0),
            'size_formatted': file_info.get('size_formatted', ''),
            'modified': str(file_info.get('modified', '')),
            'extension': file_info.get('extension', ''),
            'checksum': file_info.get('checksum', ''),
            'is_image': file_info.get('is_image', False),
            'is_video': file_info.get('is_video', False),
            'is_audio': file_info.get('is_audio', False),
            'is_document': file_info.get('is_document', False)
        }

if __name__ == "__main__":
    # Test del exportador
    try:
        from config.settings import get_config
    except ImportError:
        import sys
        from pathlib import Path
        sys.path.insert(0, str(Path(__file__).parent.parent))
        from config.settings import get_config

    config = get_config()
    exporter = MatrixResultExporter(config)
    
    print("🔮 Testing Matrix Result Exporter...")
    
    # Test con datos de ejemplo
    test_results = {
        'common_files': [
            {
                'file_a': {'name': 'test1.txt', 'rel_path': 'test1.txt', 'size': 1024},
                'file_b': {'name': 'test1.txt', 'rel_path': 'test1.txt', 'size': 1024},
                'is_identical': True,
                'similarity': 1.0
            }
        ],
        'different_files': [],
        'only_in_a': [],
        'only_in_b': [],
        'image_duplicates': [],
        'stats': {
            'total_common': 1,
            'total_different': 0,
            'total_only_a': 0,
            'total_only_b': 0,
            'total_duplicates': 0,
            'processing_time': 1.5
        }
    }
    
    # Test exportación JSON
    json_file = exporter.export_results("test_session", test_results, "json")
    print(f"JSON export: {'✅' if json_file else '❌'}")
    
    # Test exportación CSV
    csv_file = exporter.export_results("test_session", test_results, "csv")
    print(f"CSV export: {'✅' if csv_file else '❌'}")
    
    # Test exportación HTML
    html_file = exporter.export_results("test_session", test_results, "html")
    print(f"HTML export: {'✅' if html_file else '❌'}")
    
    print("\n✅ Result exporter test completed")
