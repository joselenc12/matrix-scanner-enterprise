"""
🔮 Matrix Scanner Enterprise - Preview Manager
Desarrollado por JoseL Enc. JoseTusabe
Email: dev@soloylibre.com

Gestor de vista previa para imágenes y videos
"""

import tkinter as tk
from tkinter import ttk
import threading
import os
from pathlib import Path
from typing import Dict, Any, Optional, List

try:
    from PIL import Image, ImageTk
    PILLOW_AVAILABLE = True
except ImportError:
    PILLOW_AVAILABLE = False

try:
    import cv2
    OPENCV_AVAILABLE = True
except ImportError:
    OPENCV_AVAILABLE = False

class MatrixPreviewManager:
    """Gestor de vista previa Matrix Enterprise"""
    
    def __init__(self, config):
        self.config = config
        self.preview_cache = {}
        self.max_cache_size = 50
        self.preview_size = (200, 150)
        self.video_preview_size = (300, 200)
        
        # Extensiones soportadas
        self.image_extensions = {
            '.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.tif',
            '.webp', '.svg', '.ico', '.raw', '.cr2', '.nef', '.arw'
        }
        
        self.video_extensions = {
            '.mp4', '.avi', '.mkv', '.mov', '.wmv', '.flv', '.webm',
            '.m4v', '.3gp', '.ogv', '.ts', '.mts', '.m2ts'
        }
        
        print("✅ Preview Manager initialized")
    
    def create_preview_window(self, file_info: Dict[str, Any], parent=None):
        """Crear ventana de vista previa"""
        try:
            file_path = Path(file_info.get('full_path', ''))
            
            if not file_path.exists():
                return None
            
            # Crear ventana de vista previa
            preview_window = tk.Toplevel(parent)
            preview_window.title(f"🔮 Matrix Preview - {file_path.name}")
            preview_window.geometry("800x600")
            preview_window.configure(bg='#000000')
            
            # Header
            header_frame = tk.Frame(preview_window, bg='#001100', height=60)
            header_frame.pack(fill='x', padx=5, pady=5)
            header_frame.pack_propagate(False)
            
            # Título del archivo
            title_label = tk.Label(header_frame, text=f"📄 {file_path.name}", 
                                  bg='#001100', fg='#00FF00',
                                  font=('Courier New', 14, 'bold'))
            title_label.pack(side='left', padx=10, pady=15)
            
            # Información del archivo
            info_text = f"Size: {file_info.get('size_formatted', 'N/A')} | Modified: {file_info.get('modified_str', 'N/A')}"
            info_label = tk.Label(header_frame, text=info_text,
                                 bg='#001100', fg='#008800',
                                 font=('Courier New', 10))
            info_label.pack(side='right', padx=10, pady=15)
            
            # Contenido principal
            content_frame = tk.Frame(preview_window, bg='#000000')
            content_frame.pack(fill='both', expand=True, padx=5, pady=5)
            
            # Determinar tipo de archivo y crear vista previa
            extension = file_path.suffix.lower()
            
            if extension in self.image_extensions:
                self._create_image_preview(content_frame, file_path, file_info)
            elif extension in self.video_extensions:
                self._create_video_preview(content_frame, file_path, file_info)
            else:
                self._create_text_preview(content_frame, file_path, file_info)
            
            # Footer con botones
            footer_frame = tk.Frame(preview_window, bg='#001100', height=50)
            footer_frame.pack(fill='x', padx=5, pady=5)
            footer_frame.pack_propagate(False)
            
            # Botón cerrar
            close_btn = tk.Button(footer_frame, text="🚀 [CLOSE PREVIEW]",
                                 command=preview_window.destroy,
                                 bg='#003300', fg='#00FF00',
                                 font=('Courier New', 12, 'bold'),
                                 padx=20, pady=5)
            close_btn.pack(side='right', padx=10, pady=10)
            
            # Botón abrir en explorador
            open_btn = tk.Button(footer_frame, text="📁 [OPEN IN EXPLORER]",
                                command=lambda: self._open_in_explorer(file_path),
                                bg='#003300', fg='#00FF00',
                                font=('Courier New', 12, 'bold'),
                                padx=20, pady=5)
            open_btn.pack(side='right', padx=10, pady=10)
            
            return preview_window
            
        except Exception as e:
            print(f"⚠️ Error creating preview window: {e}")
            return None
    
    def _create_image_preview(self, parent, file_path: Path, file_info: Dict[str, Any]):
        """Crear vista previa de imagen"""
        try:
            if not PILLOW_AVAILABLE:
                self._create_no_preview(parent, "Pillow not available for image preview")
                return
            
            # Frame principal para imagen
            image_frame = tk.Frame(parent, bg='#000000')
            image_frame.pack(fill='both', expand=True)
            
            # Cargar y redimensionar imagen
            try:
                with Image.open(file_path) as img:
                    # Obtener información de la imagen
                    img_info = f"Resolution: {img.size[0]}x{img.size[1]} | Mode: {img.mode}"
                    
                    # Calcular tamaño para vista previa
                    max_size = (600, 400)
                    img.thumbnail(max_size, Image.Resampling.LANCZOS)
                    
                    # Convertir para Tkinter
                    photo = ImageTk.PhotoImage(img)
                    
                    # Mostrar imagen
                    img_label = tk.Label(image_frame, image=photo, bg='#000000')
                    img_label.image = photo  # Mantener referencia
                    img_label.pack(expand=True)
                    
                    # Información de la imagen
                    info_label = tk.Label(image_frame, text=img_info,
                                         bg='#000000', fg='#00FF41',
                                         font=('Courier New', 10))
                    info_label.pack(pady=10)
                    
            except Exception as e:
                self._create_no_preview(image_frame, f"Error loading image: {str(e)[:50]}")
                
        except Exception as e:
            print(f"⚠️ Error creating image preview: {e}")
            self._create_no_preview(parent, "Error creating image preview")
    
    def _create_video_preview(self, parent, file_path: Path, file_info: Dict[str, Any]):
        """Crear vista previa de video"""
        try:
            # Frame principal para video
            video_frame = tk.Frame(parent, bg='#000000')
            video_frame.pack(fill='both', expand=True)
            
            if not OPENCV_AVAILABLE:
                self._create_no_preview(video_frame, "OpenCV not available for video preview")
                return
            
            # Intentar extraer frame del video
            try:
                cap = cv2.VideoCapture(str(file_path))
                
                if cap.isOpened():
                    # Obtener información del video
                    fps = cap.get(cv2.CAP_PROP_FPS)
                    frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
                    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
                    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
                    duration = frame_count / fps if fps > 0 else 0
                    
                    video_info = f"Resolution: {width}x{height} | FPS: {fps:.1f} | Duration: {duration:.1f}s | Frames: {frame_count:,}"
                    
                    # Extraer frame del medio del video
                    cap.set(cv2.CAP_PROP_POS_FRAMES, frame_count // 2)
                    ret, frame = cap.read()
                    
                    if ret and PILLOW_AVAILABLE:
                        # Convertir BGR a RGB
                        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                        
                        # Crear imagen PIL
                        img = Image.fromarray(frame_rgb)
                        
                        # Redimensionar
                        max_size = (600, 400)
                        img.thumbnail(max_size, Image.Resampling.LANCZOS)
                        
                        # Convertir para Tkinter
                        photo = ImageTk.PhotoImage(img)
                        
                        # Mostrar frame
                        frame_label = tk.Label(video_frame, image=photo, bg='#000000')
                        frame_label.image = photo  # Mantener referencia
                        frame_label.pack(expand=True)
                        
                        # Información del video
                        info_label = tk.Label(video_frame, text=video_info,
                                             bg='#000000', fg='#00FF41',
                                             font=('Courier New', 10))
                        info_label.pack(pady=10)
                        
                        # Etiqueta de video
                        video_label = tk.Label(video_frame, text="🎬 VIDEO PREVIEW (Middle Frame)",
                                              bg='#000000', fg='#FFFF00',
                                              font=('Courier New', 12, 'bold'))
                        video_label.pack(pady=5)
                    else:
                        self._create_no_preview(video_frame, "Could not extract video frame")
                    
                    cap.release()
                else:
                    self._create_no_preview(video_frame, "Could not open video file")
                    
            except Exception as e:
                self._create_no_preview(video_frame, f"Error processing video: {str(e)[:50]}")
                
        except Exception as e:
            print(f"⚠️ Error creating video preview: {e}")
            self._create_no_preview(parent, "Error creating video preview")
    
    def _create_text_preview(self, parent, file_path: Path, file_info: Dict[str, Any]):
        """Crear vista previa de archivo de texto"""
        try:
            # Frame principal para texto
            text_frame = tk.Frame(parent, bg='#000000')
            text_frame.pack(fill='both', expand=True, padx=10, pady=10)
            
            # Título
            title_label = tk.Label(text_frame, text="📄 FILE CONTENT PREVIEW",
                                  bg='#000000', fg='#00FF41',
                                  font=('Courier New', 14, 'bold'))
            title_label.pack(pady=(0, 10))
            
            # Área de texto con scroll
            text_widget = tk.Text(text_frame, bg='#001100', fg='#00FF00',
                                 font=('Courier New', 10),
                                 wrap=tk.WORD, height=20)
            
            scrollbar = ttk.Scrollbar(text_frame, orient="vertical", command=text_widget.yview)
            text_widget.configure(yscrollcommand=scrollbar.set)
            
            text_widget.pack(side="left", fill="both", expand=True)
            scrollbar.pack(side="right", fill="y")
            
            # Intentar leer archivo
            try:
                # Detectar si es archivo de texto
                with open(file_path, 'rb') as f:
                    sample = f.read(1024)
                    
                # Verificar si es texto
                try:
                    sample.decode('utf-8')
                    is_text = True
                except UnicodeDecodeError:
                    is_text = False
                
                if is_text and file_path.stat().st_size < 1024 * 1024:  # < 1MB
                    # Leer archivo de texto
                    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                        content = f.read(5000)  # Primeros 5000 caracteres
                        
                    text_widget.insert('1.0', content)
                    
                    if file_path.stat().st_size > 5000:
                        text_widget.insert('end', f"\n\n... [File truncated - showing first 5000 characters of {file_path.stat().st_size:,} total]")
                else:
                    # Archivo binario o muy grande
                    text_widget.insert('1.0', f"📄 FILE INFORMATION:\n\n")
                    text_widget.insert('end', f"Name: {file_path.name}\n")
                    text_widget.insert('end', f"Size: {file_info.get('size_formatted', 'N/A')}\n")
                    text_widget.insert('end', f"Type: {file_path.suffix.upper() if file_path.suffix else 'No extension'}\n")
                    text_widget.insert('end', f"Modified: {file_info.get('modified_str', 'N/A')}\n\n")
                    
                    if not is_text:
                        text_widget.insert('end', "🔒 BINARY FILE - Cannot display content as text\n\n")
                    else:
                        text_widget.insert('end', "📄 FILE TOO LARGE - Preview not available for files > 1MB\n\n")
                    
                    text_widget.insert('end', "💡 Use 'Open in Explorer' to access the file with appropriate application.")
                
                text_widget.config(state='disabled')
                
            except Exception as e:
                text_widget.insert('1.0', f"❌ Error reading file: {str(e)}")
                text_widget.config(state='disabled')
                
        except Exception as e:
            print(f"⚠️ Error creating text preview: {e}")
            self._create_no_preview(parent, "Error creating text preview")
    
    def _create_no_preview(self, parent, message: str):
        """Crear mensaje de no vista previa disponible"""
        no_preview_frame = tk.Frame(parent, bg='#000000')
        no_preview_frame.pack(fill='both', expand=True)
        
        # Icono
        icon_label = tk.Label(no_preview_frame, text="📄",
                             bg='#000000', fg='#666666',
                             font=('Courier New', 48))
        icon_label.pack(expand=True)
        
        # Mensaje
        msg_label = tk.Label(no_preview_frame, text=message,
                            bg='#000000', fg='#666666',
                            font=('Courier New', 12))
        msg_label.pack(pady=10)
    
    def _open_in_explorer(self, file_path: Path):
        """Abrir archivo en explorador del sistema"""
        try:
            import subprocess
            import platform
            
            system = platform.system()
            
            if system == "Windows":
                subprocess.run(['explorer', '/select,', str(file_path)])
            elif system == "Darwin":  # macOS
                subprocess.run(['open', '-R', str(file_path)])
            else:  # Linux
                subprocess.run(['xdg-open', str(file_path.parent)])
                
        except Exception as e:
            print(f"⚠️ Error opening in explorer: {e}")
    
    def create_thumbnail(self, file_path: Path, size: tuple = None) -> Optional[ImageTk.PhotoImage]:
        """Crear miniatura de imagen"""
        try:
            if not PILLOW_AVAILABLE:
                return None
            
            if size is None:
                size = self.preview_size
            
            # Verificar cache
            cache_key = f"{file_path}_{size}"
            if cache_key in self.preview_cache:
                return self.preview_cache[cache_key]
            
            # Crear miniatura
            with Image.open(file_path) as img:
                img.thumbnail(size, Image.Resampling.LANCZOS)
                photo = ImageTk.PhotoImage(img)
                
                # Guardar en cache
                if len(self.preview_cache) >= self.max_cache_size:
                    # Limpiar cache más antiguo
                    oldest_key = next(iter(self.preview_cache))
                    del self.preview_cache[oldest_key]
                
                self.preview_cache[cache_key] = photo
                return photo
                
        except Exception as e:
            print(f"⚠️ Error creating thumbnail: {e}")
            return None
    
    def clear_cache(self):
        """Limpiar cache de vista previa"""
        self.preview_cache.clear()
        print("✅ Preview cache cleared")

if __name__ == "__main__":
    # Test del preview manager
    print("🔮 Testing Matrix Preview Manager...")
    
    # Test básico
    class MockConfig:
        pass
    
    config = MockConfig()
    preview_manager = MatrixPreviewManager(config)
    
    print(f"Image extensions: {len(preview_manager.image_extensions)}")
    print(f"Video extensions: {len(preview_manager.video_extensions)}")
    print(f"Pillow available: {PILLOW_AVAILABLE}")
    print(f"OpenCV available: {OPENCV_AVAILABLE}")
    
    print("\n✅ Preview manager test completed")
