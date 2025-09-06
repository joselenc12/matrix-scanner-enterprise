"""
🔮 Matrix Scanner Enterprise - Matrix Interface
Desarrollado por JoseL Enc. JoseTusabe
Email: dev@soloylibre.com

Interfaz Matrix ultra optimizada y profesional
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import threading
import queue
import random
import time
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, Optional, Callable

class MatrixInterface:
    """Interfaz Matrix Enterprise ultra optimizada"""
    
    def __init__(self, config):
        self.config = config
        self.root = tk.Tk()
        
        # Variables de estado
        self.scanning = False
        self.cancel_requested = False
        self.current_session_id = None
        
        # Variables de UI
        self.dir_a = tk.StringVar()
        self.dir_b = tk.StringVar()
        self.status_text = tk.StringVar(value="MATRIX SCANNER ENTERPRISE [READY]")
        self.matrix_code = tk.StringVar(value="[STANDBY]")
        self.progress_var = tk.DoubleVar()
        self.progress_text = tk.StringVar(value="Ready to scan")
        self.phase_text = tk.StringVar(value="Awaiting commands...")
        
        # Opciones de escaneo
        self.include_subdirs = tk.BooleanVar(value=config.scanning.include_subdirs)
        self.show_hidden = tk.BooleanVar(value=config.scanning.include_hidden)
        self.verify_checksums = tk.BooleanVar(value=config.scanning.verify_checksums)
        self.detect_duplicates = tk.BooleanVar(value=config.scanning.detect_duplicates)
        self.show_previews = tk.BooleanVar(value=config.scanning.show_previews)
        self.animated_icons = tk.BooleanVar(value=config.ui.animations)
        self.auto_save = tk.BooleanVar(value=config.ui.auto_save)
        
        # Sistema de comunicación thread-safe
        self.update_queue = queue.Queue()
        
        # Callbacks externos
        self.on_start_scan: Optional[Callable] = None
        self.on_abort_scan: Optional[Callable] = None
        self.on_export_results: Optional[Callable] = None
        
        # Configurar interfaz
        self.setup_matrix_theme()
        self.create_interface()
        self.start_matrix_effects()
        self.process_updates()
        
        # Configurar cierre
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
    
    def setup_matrix_theme(self):
        """Configurar tema Matrix Enterprise"""
        self.root.title("🔮 MATRIX SCANNER ENTERPRISE - Professional Directory Comparator | JoseTusabe")
        self.root.geometry(f"{self.config.ui.window_width}x{self.config.ui.window_height}")
        self.root.minsize(1400, 900)
        
        # Paleta Matrix Enterprise
        self.colors = {
            'bg': '#000000',           # Negro Matrix
            'panel': '#001100',        # Verde muy oscuro
            'card': '#002200',         # Verde oscuro
            'text': '#00FF00',         # Verde Matrix
            'bright': '#00FF41',       # Verde brillante
            'dim': '#008800',          # Verde apagado
            'red': '#FF0000',          # Rojo alerta
            'blue': '#0088FF',         # Azul cyber
            'yellow': '#FFFF00',       # Amarillo
            'orange': '#FF8800',       # Naranja
            'purple': '#8800FF',       # Púrpura
            'cyan': '#00FFFF',         # Cian
            'border': '#00AA00',       # Verde borde
            'button': '#003300',       # Verde botón
            'hover': '#004400',        # Verde hover
            'success': '#00AA00',      # Verde éxito
            'warning': '#FFAA00',      # Naranja advertencia
            'error': '#AA0000'         # Rojo error
        }
        
        self.root.configure(bg=self.colors['bg'])
        
        # Fuentes Matrix Enterprise
        self.fonts = {
            'title': (self.config.ui.font_family, 22, 'bold'),
            'subtitle': (self.config.ui.font_family, 16, 'bold'),
            'normal': (self.config.ui.font_family, 11),
            'small': (self.config.ui.font_family, 9),
            'code': ('Consolas', 10),
            'big': (self.config.ui.font_family, 26, 'bold'),
            'huge': (self.config.ui.font_family, 30, 'bold')
        }
        
        self.center_window()
    
    def center_window(self):
        """Centrar ventana en pantalla"""
        self.root.update_idletasks()
        w = self.root.winfo_width()
        h = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (w // 2)
        y = (self.root.winfo_screenheight() // 2) - (h // 2)
        self.root.geometry(f"{w}x{h}+{x}+{y}")
    
    def create_interface(self):
        """Crear interfaz principal"""
        # Frame principal con scroll
        main_canvas = tk.Canvas(self.root, bg=self.colors['bg'], highlightthickness=0)
        scrollbar = ttk.Scrollbar(self.root, orient="vertical", command=main_canvas.yview)
        scrollable_frame = tk.Frame(main_canvas, bg=self.colors['bg'])
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: main_canvas.configure(scrollregion=main_canvas.bbox("all"))
        )
        
        main_canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        main_canvas.configure(yscrollcommand=scrollbar.set)
        
        main_canvas.pack(side="left", fill="both", expand=True, padx=15, pady=15)
        scrollbar.pack(side="right", fill="y")
        
        # Crear secciones
        self.create_header(scrollable_frame)
        self.create_directory_section(scrollable_frame)
        self.create_options_section(scrollable_frame)
        self.create_filters_section(scrollable_frame)
        self.create_control_section(scrollable_frame)
        self.create_results_section(scrollable_frame)
        self.create_footer(scrollable_frame)
        
        # Configurar scroll con mouse wheel
        def _on_mousewheel(event):
            main_canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        main_canvas.bind_all("<MouseWheel>", _on_mousewheel)
    
    def create_header(self, parent):
        """Crear header Matrix Enterprise"""
        header = tk.Frame(parent, bg=self.colors['panel'], relief='solid', bd=3)
        header.pack(fill='x', pady=(0, 20))
        
        inner = tk.Frame(header, bg=self.colors['panel'])
        inner.pack(fill='x', padx=30, pady=30)
        
        # Título principal con efectos
        title_frame = tk.Frame(inner, bg=self.colors['panel'])
        title_frame.pack()
        
        self.title_icon1 = tk.Label(title_frame, text="🔮", bg=self.colors['panel'],
                                   fg=self.colors['bright'], font=self.fonts['huge'])
        self.title_icon1.pack(side='left', padx=(0, 20))
        
        title_label = tk.Label(title_frame, text="M A T R I X   S C A N N E R   E N T E R P R I S E",
                              bg=self.colors['panel'], fg=self.colors['bright'],
                              font=self.fonts['big'])
        title_label.pack(side='left')
        
        self.title_icon2 = tk.Label(title_frame, text="🔮", bg=self.colors['panel'],
                                   fg=self.colors['bright'], font=self.fonts['huge'])
        self.title_icon2.pack(side='right', padx=(20, 0))
        
        # Subtítulo
        subtitle = tk.Label(inner, text="PROFESSIONAL DIRECTORY COMPARATOR - ENTERPRISE EDITION",
                           bg=self.colors['panel'], fg=self.colors['text'],
                           font=self.fonts['subtitle'])
        subtitle.pack(pady=(20, 0))
        
        # Info del desarrollador
        dev_info = tk.Label(inner, text="[DEVELOPED BY: JoseL Enc. JoseTusabe | dev@soloylibre.com | BRONX, NY]",
                           bg=self.colors['panel'], fg=self.colors['dim'],
                           font=self.fonts['small'])
        dev_info.pack(pady=(10, 0))
        
        # Estado del sistema
        status_frame = tk.Frame(inner, bg=self.colors['panel'])
        status_frame.pack(fill='x', pady=(25, 0))
        
        # Estado izquierdo
        left_status = tk.Frame(status_frame, bg=self.colors['panel'])
        left_status.pack(side='left')
        
        self.status_icon = tk.Label(left_status, text="🔮", bg=self.colors['panel'],
                                   fg=self.colors['cyan'], font=self.fonts['normal'])
        self.status_icon.pack(side='left')
        
        tk.Label(left_status, text="SYSTEM STATUS:", bg=self.colors['panel'],
                fg=self.colors['text'], font=self.fonts['normal']).pack(side='left', padx=(10, 0))
        
        self.status_label = tk.Label(left_status, textvariable=self.status_text,
                                    bg=self.colors['panel'], fg=self.colors['bright'],
                                    font=self.fonts['normal'])
        self.status_label.pack(side='left', padx=(15, 0))
        
        # Código Matrix derecho
        self.code_label = tk.Label(status_frame, textvariable=self.matrix_code,
                                  bg=self.colors['panel'], fg=self.colors['blue'],
                                  font=self.fonts['code'])
        self.code_label.pack(side='right')
    
    def create_directory_section(self, parent):
        """Crear sección de directorios"""
        section = tk.Frame(parent, bg=self.colors['card'], relief='solid', bd=2)
        section.pack(fill='x', pady=(0, 20))
        
        inner = tk.Frame(section, bg=self.colors['card'])
        inner.pack(fill='x', padx=30, pady=25)
        
        # Título de sección
        title_frame = tk.Frame(inner, bg=self.colors['card'])
        title_frame.pack(fill='x', pady=(0, 25))
        
        self.dir_icon = tk.Label(title_frame, text="📁", bg=self.colors['card'],
                                fg=self.colors['yellow'], font=self.fonts['title'])
        self.dir_icon.pack(side='left')
        
        tk.Label(title_frame, text="DIRECTORY SELECTION MATRIX",
                bg=self.colors['card'], fg=self.colors['bright'],
                font=self.fonts['subtitle']).pack(side='left', padx=(20, 0))
        
        # Directorio A
        self.create_directory_input(inner, "A", self.dir_a, "[PRIMARY DIRECTORY]")
        
        # Separador visual
        separator = tk.Frame(inner, bg=self.colors['border'], height=3)
        separator.pack(fill='x', pady=20)
        
        # Directorio B
        self.create_directory_input(inner, "B", self.dir_b, "[SECONDARY DIRECTORY]")
    
    def create_directory_input(self, parent, dir_type, var, label_text):
        """Crear input de directorio optimizado"""
        dir_frame = tk.Frame(parent, bg=self.colors['card'])
        dir_frame.pack(fill='x', pady=(0, 15))
        
        # Etiqueta
        tk.Label(dir_frame, text=label_text, bg=self.colors['card'],
                fg=self.colors['text'], font=self.fonts['normal']).pack(anchor='w')
        
        # Input frame
        input_frame = tk.Frame(dir_frame, bg=self.colors['card'])
        input_frame.pack(fill='x', pady=(10, 0))
        
        # Entry con validación
        entry = tk.Entry(input_frame, textvariable=var,
                        bg=self.colors['bg'], fg=self.colors['text'],
                        font=self.fonts['code'], insertbackground=self.colors['bright'],
                        relief='solid', bd=2)
        entry.pack(side='left', fill='x', expand=True, padx=(0, 20))
        
        # Botón browse mejorado
        btn = tk.Button(input_frame, text=f"📂 [BROWSE {dir_type}]",
                       command=lambda: self.select_directory(dir_type),
                       bg=self.colors['button'], fg=self.colors['bright'],
                       font=self.fonts['normal'], relief='solid', bd=3,
                       padx=30, pady=8, cursor='hand2',
                       activebackground=self.colors['hover'])
        btn.pack(side='right')
        
        # Info label con validación
        info_label = tk.Label(dir_frame, text="No directory selected",
                             bg=self.colors['card'], fg=self.colors['dim'],
                             font=self.fonts['small'])
        info_label.pack(anchor='w', pady=(8, 0))
        
        # Guardar referencia
        setattr(self, f'info_{dir_type.lower()}', info_label)
        
        # Bind para validación en tiempo real
        var.trace('w', lambda *args: self.validate_directory(dir_type, var.get()))
    
    def create_options_section(self, parent):
        """Crear sección de opciones"""
        section = tk.Frame(parent, bg=self.colors['card'], relief='solid', bd=2)
        section.pack(fill='x', pady=(0, 20))
        
        inner = tk.Frame(section, bg=self.colors['card'])
        inner.pack(fill='x', padx=30, pady=25)
        
        # Título
        title_frame = tk.Frame(inner, bg=self.colors['card'])
        title_frame.pack(fill='x', pady=(0, 25))
        
        tk.Label(title_frame, text="⚙️", bg=self.colors['card'],
                fg=self.colors['orange'], font=self.fonts['title']).pack(side='left')
        
        tk.Label(title_frame, text="MATRIX SCANNING OPTIONS",
                bg=self.colors['card'], fg=self.colors['bright'],
                font=self.fonts['subtitle']).pack(side='left', padx=(20, 0))
        
        # Opciones en tres columnas
        options_frame = tk.Frame(inner, bg=self.colors['card'])
        options_frame.pack(fill='x')
        
        # Columna izquierda - Core
        left_col = tk.Frame(options_frame, bg=self.colors['card'])
        left_col.pack(side='left', fill='both', expand=True, padx=(0, 25))
        
        tk.Label(left_col, text="[CORE OPTIONS]:", bg=self.colors['card'],
                fg=self.colors['blue'], font=self.fonts['normal']).pack(anchor='w', pady=(0, 15))
        
        core_options = [
            (self.include_subdirs, "📁 Include subdirectories (recursive)"),
            (self.verify_checksums, "🔐 Verify file integrity (checksums)"),
            (self.detect_duplicates, "🖼️ Detect image duplicates"),
            (self.show_hidden, "👁️ Show hidden files")
        ]
        
        for var, text in core_options:
            self.create_checkbox(left_col, var, text)
        
        # Columna centro - Advanced
        center_col = tk.Frame(options_frame, bg=self.colors['card'])
        center_col.pack(side='left', fill='both', expand=True, padx=(0, 25))
        
        tk.Label(center_col, text="[ADVANCED OPTIONS]:", bg=self.colors['card'],
                fg=self.colors['blue'], font=self.fonts['normal']).pack(anchor='w', pady=(0, 15))
        
        advanced_options = [
            (self.show_previews, "🖼️ Generate image previews"),
            (self.auto_save, "💾 Auto-save results")
        ]
        
        for var, text in advanced_options:
            self.create_checkbox(center_col, var, text)
        
        # Columna derecha - UI
        right_col = tk.Frame(options_frame, bg=self.colors['card'])
        right_col.pack(side='right', fill='both', expand=True)
        
        tk.Label(right_col, text="[UI OPTIONS]:", bg=self.colors['card'],
                fg=self.colors['blue'], font=self.fonts['normal']).pack(anchor='w', pady=(0, 15))
        
        ui_options = [
            (self.animated_icons, "🎬 Animated icons")
        ]
        
        for var, text in ui_options:
            self.create_checkbox(right_col, var, text)

    def create_filters_section(self, parent):
        """Crear sección de filtros avanzados"""
        section = tk.Frame(parent, bg=self.colors['card'], relief='solid', bd=2)
        section.pack(fill='x', pady=(0, 20))

        inner = tk.Frame(section, bg=self.colors['card'])
        inner.pack(fill='x', padx=30, pady=25)

        # Título
        title_frame = tk.Frame(inner, bg=self.colors['card'])
        title_frame.pack(fill='x', pady=(0, 25))

        tk.Label(title_frame, text="🔍", bg=self.colors['card'],
                fg=self.colors['cyan'], font=self.fonts['title']).pack(side='left')

        tk.Label(title_frame, text="ADVANCED FILTERS & PREVIEW",
                bg=self.colors['card'], fg=self.colors['bright'],
                font=self.fonts['subtitle']).pack(side='left', padx=(20, 0))

        # Filtros en dos columnas
        filters_frame = tk.Frame(inner, bg=self.colors['card'])
        filters_frame.pack(fill='x')

        # Columna izquierda - Filtros de archivo
        left_filters = tk.Frame(filters_frame, bg=self.colors['card'])
        left_filters.pack(side='left', fill='both', expand=True, padx=(0, 25))

        tk.Label(left_filters, text="[FILE FILTERS]:", bg=self.colors['card'],
                fg=self.colors['blue'], font=self.fonts['normal']).pack(anchor='w', pady=(0, 15))

        # Variables de filtro
        self.filter_images_only = tk.BooleanVar(value=False)
        self.filter_videos_only = tk.BooleanVar(value=False)
        self.filter_documents_only = tk.BooleanVar(value=False)
        self.filter_large_files = tk.BooleanVar(value=False)
        self.filter_recent_files = tk.BooleanVar(value=False)

        file_filters = [
            (self.filter_images_only, "🖼️ Images only (.jpg, .png, .gif, etc.)"),
            (self.filter_videos_only, "🎬 Videos only (.mp4, .avi, .mkv, etc.)"),
            (self.filter_documents_only, "📄 Documents only (.pdf, .doc, .txt, etc.)"),
            (self.filter_large_files, "📦 Large files only (>100MB)"),
            (self.filter_recent_files, "🕒 Recent files only (last 30 days)")
        ]

        for var, text in file_filters:
            self.create_checkbox(left_filters, var, text)

        # Filtros de tamaño personalizado
        size_frame = tk.Frame(left_filters, bg=self.colors['card'])
        size_frame.pack(fill='x', pady=(15, 0))

        tk.Label(size_frame, text="📏 Size Range (MB):", bg=self.colors['card'],
                fg=self.colors['text'], font=self.fonts['small']).pack(anchor='w')

        size_input_frame = tk.Frame(size_frame, bg=self.colors['card'])
        size_input_frame.pack(fill='x', pady=(5, 0))

        tk.Label(size_input_frame, text="Min:", bg=self.colors['card'],
                fg=self.colors['text'], font=self.fonts['small']).pack(side='left')

        self.size_min_var = tk.StringVar(value="0")
        size_min_entry = tk.Entry(size_input_frame, textvariable=self.size_min_var,
                                 bg=self.colors['bg'], fg=self.colors['text'],
                                 font=self.fonts['small'], width=8)
        size_min_entry.pack(side='left', padx=(5, 15))

        tk.Label(size_input_frame, text="Max:", bg=self.colors['card'],
                fg=self.colors['text'], font=self.fonts['small']).pack(side='left')

        self.size_max_var = tk.StringVar(value="")
        size_max_entry = tk.Entry(size_input_frame, textvariable=self.size_max_var,
                                 bg=self.colors['bg'], fg=self.colors['text'],
                                 font=self.fonts['small'], width=8)
        size_max_entry.pack(side='left', padx=(5, 0))

        # Columna derecha - Filtros de comparación y vista previa
        right_filters = tk.Frame(filters_frame, bg=self.colors['card'])
        right_filters.pack(side='right', fill='both', expand=True)

        tk.Label(right_filters, text="[COMPARISON FILTERS]:", bg=self.colors['card'],
                fg=self.colors['blue'], font=self.fonts['normal']).pack(anchor='w', pady=(0, 15))

        # Variables de filtro de comparación
        self.filter_identical_only = tk.BooleanVar(value=False)
        self.filter_different_only = tk.BooleanVar(value=False)
        self.filter_unique_only = tk.BooleanVar(value=False)
        self.filter_duplicates_only = tk.BooleanVar(value=False)
        self.enable_preview = tk.BooleanVar(value=True)

        comparison_filters = [
            (self.filter_identical_only, "✅ Identical files only"),
            (self.filter_different_only, "🔄 Different files only"),
            (self.filter_unique_only, "🔹 Unique files only"),
            (self.filter_duplicates_only, "🖼️ Duplicates only"),
            (self.enable_preview, "👁️ Enable file preview")
        ]

        for var, text in comparison_filters:
            self.create_checkbox(right_filters, var, text)

        # Filtro de similitud
        similarity_frame = tk.Frame(right_filters, bg=self.colors['card'])
        similarity_frame.pack(fill='x', pady=(15, 0))

        tk.Label(similarity_frame, text="🎯 Similarity Range (%):", bg=self.colors['card'],
                fg=self.colors['text'], font=self.fonts['small']).pack(anchor='w')

        similarity_input_frame = tk.Frame(similarity_frame, bg=self.colors['card'])
        similarity_input_frame.pack(fill='x', pady=(5, 0))

        tk.Label(similarity_input_frame, text="Min:", bg=self.colors['card'],
                fg=self.colors['text'], font=self.fonts['small']).pack(side='left')

        self.similarity_min_var = tk.StringVar(value="0")
        similarity_min_entry = tk.Entry(similarity_input_frame, textvariable=self.similarity_min_var,
                                       bg=self.colors['bg'], fg=self.colors['text'],
                                       font=self.fonts['small'], width=8)
        similarity_min_entry.pack(side='left', padx=(5, 15))

        tk.Label(similarity_input_frame, text="Max:", bg=self.colors['card'],
                fg=self.colors['text'], font=self.fonts['small']).pack(side='left')

        self.similarity_max_var = tk.StringVar(value="100")
        similarity_max_entry = tk.Entry(similarity_input_frame, textvariable=self.similarity_max_var,
                                       bg=self.colors['bg'], fg=self.colors['text'],
                                       font=self.fonts['small'], width=8)
        similarity_max_entry.pack(side='left', padx=(5, 0))

        # Botones de filtro
        filter_buttons_frame = tk.Frame(inner, bg=self.colors['card'])
        filter_buttons_frame.pack(fill='x', pady=(25, 0))

        # Botón aplicar filtros
        apply_filters_btn = tk.Button(filter_buttons_frame, text="🔍 [APPLY FILTERS]",
                                     command=self.apply_filters,
                                     bg=self.colors['button'], fg=self.colors['bright'],
                                     font=self.fonts['normal'], relief='solid', bd=2,
                                     padx=25, pady=8, cursor='hand2')
        apply_filters_btn.pack(side='left', padx=(0, 15))

        # Botón limpiar filtros
        clear_filters_btn = tk.Button(filter_buttons_frame, text="🧹 [CLEAR FILTERS]",
                                     command=self.clear_filters,
                                     bg=self.colors['button'], fg=self.colors['text'],
                                     font=self.fonts['normal'], relief='solid', bd=2,
                                     padx=25, pady=8, cursor='hand2')
        clear_filters_btn.pack(side='left', padx=(0, 15))

        # Botón filtros inteligentes
        smart_filters_btn = tk.Button(filter_buttons_frame, text="🧠 [SMART FILTERS]",
                                     command=self.show_smart_filters,
                                     bg=self.colors['button'], fg=self.colors['cyan'],
                                     font=self.fonts['normal'], relief='solid', bd=2,
                                     padx=25, pady=8, cursor='hand2')
        smart_filters_btn.pack(side='left')

        # Estado de filtros
        self.filter_status_label = tk.Label(filter_buttons_frame, text="No filters applied",
                                           bg=self.colors['card'], fg=self.colors['dim'],
                                           font=self.fonts['small'])
        self.filter_status_label.pack(side='right', padx=(15, 0))

    def create_control_section(self, parent):
        """Crear sección de control"""
        section = tk.Frame(parent, bg=self.colors['card'], relief='solid', bd=2)
        section.pack(fill='x', pady=(0, 20))

        inner = tk.Frame(section, bg=self.colors['card'])
        inner.pack(fill='x', padx=30, pady=25)

        # Título
        title_frame = tk.Frame(inner, bg=self.colors['card'])
        title_frame.pack(fill='x', pady=(0, 25))

        tk.Label(title_frame, text="🎮", bg=self.colors['card'],
                fg=self.colors['purple'], font=self.fonts['title']).pack(side='left')

        tk.Label(title_frame, text="MATRIX CONTROL PANEL",
                bg=self.colors['card'], fg=self.colors['bright'],
                font=self.fonts['subtitle']).pack(side='left', padx=(20, 0))

        # Botones de control
        control_frame = tk.Frame(inner, bg=self.colors['card'])
        control_frame.pack(fill='x')

        # Botón START
        self.btn_start = tk.Button(control_frame, text="🚀 [START MATRIX SCAN]",
                                  command=self.start_scan,
                                  bg=self.colors['success'], fg=self.colors['bg'],
                                  font=self.fonts['subtitle'], relief='solid', bd=3,
                                  padx=50, pady=20, cursor='hand2',
                                  activebackground=self.colors['bright'])
        self.btn_start.pack(side='left', padx=(0, 25))

        # Botón ABORT
        self.btn_abort = tk.Button(control_frame, text="🛑 [ABORT SCAN]",
                                  command=self.abort_scan,
                                  bg=self.colors['red'], fg=self.colors['bright'],
                                  font=self.fonts['normal'], relief='solid', bd=3,
                                  padx=40, pady=20, cursor='hand2', state='disabled',
                                  activebackground=self.colors['error'])
        self.btn_abort.pack(side='right', padx=(25, 0))

        # Panel de progreso
        progress_frame = tk.Frame(control_frame, bg=self.colors['card'])
        progress_frame.pack(side='left', fill='x', expand=True, padx=(0, 25))

        # Fase actual
        phase_frame = tk.Frame(progress_frame, bg=self.colors['card'])
        phase_frame.pack(fill='x')

        self.phase_icon = tk.Label(phase_frame, text="⏳", bg=self.colors['card'],
                                  fg=self.colors['cyan'], font=self.fonts['normal'])
        self.phase_icon.pack(side='left')

        tk.Label(phase_frame, text="[PHASE]:", bg=self.colors['card'],
                fg=self.colors['text'], font=self.fonts['small']).pack(side='left', padx=(10, 0))

        self.phase_label = tk.Label(phase_frame, textvariable=self.phase_text,
                                   bg=self.colors['card'], fg=self.colors['bright'],
                                   font=self.fonts['small'])
        self.phase_label.pack(side='left', padx=(10, 0))

        # Barra de progreso
        progress_bar_frame = tk.Frame(progress_frame, bg=self.colors['card'])
        progress_bar_frame.pack(fill='x', pady=(10, 0))

        tk.Label(progress_bar_frame, text="[PROGRESS]:", bg=self.colors['card'],
                fg=self.colors['text'], font=self.fonts['small']).pack(anchor='w')

        # Configurar estilo de progress bar
        style = ttk.Style()
        style.theme_use('clam')
        style.configure("Matrix.Horizontal.TProgressbar",
                       background=self.colors['bright'],
                       troughcolor=self.colors['bg'],
                       borderwidth=2,
                       lightcolor=self.colors['bright'],
                       darkcolor=self.colors['bright'])

        self.progress_bar = ttk.Progressbar(progress_bar_frame,
                                           variable=self.progress_var,
                                           maximum=100, length=500,
                                           mode='determinate',
                                           style="Matrix.Horizontal.TProgressbar")
        self.progress_bar.pack(fill='x', pady=(5, 0))

        # Porcentaje
        self.progress_percent = tk.Label(progress_bar_frame, text="0%",
                                        bg=self.colors['card'], fg=self.colors['yellow'],
                                        font=self.fonts['normal'])
        self.progress_percent.pack(anchor='e', pady=(5, 0))

    def create_results_section(self, parent):
        """Crear sección de resultados"""
        section = tk.Frame(parent, bg=self.colors['card'], relief='solid', bd=2)
        section.pack(fill='both', expand=True, pady=(0, 20))

        inner = tk.Frame(section, bg=self.colors['card'])
        inner.pack(fill='both', expand=True, padx=30, pady=25)

        # Título
        title_frame = tk.Frame(inner, bg=self.colors['card'])
        title_frame.pack(fill='x', pady=(0, 25))

        tk.Label(title_frame, text="📊", bg=self.colors['card'],
                fg=self.colors['cyan'], font=self.fonts['title']).pack(side='left')

        tk.Label(title_frame, text="MATRIX SCAN RESULTS",
                bg=self.colors['card'], fg=self.colors['bright'],
                font=self.fonts['subtitle']).pack(side='left', padx=(20, 0))

        # Contador de resultados
        self.results_counter = tk.Label(title_frame, text="[AWAITING SCAN]",
                                       bg=self.colors['card'], fg=self.colors['blue'],
                                       font=self.fonts['normal'])
        self.results_counter.pack(side='right')

        # Botones de exportación
        export_frame = tk.Frame(title_frame, bg=self.colors['card'])
        export_frame.pack(side='right', padx=(0, 20))

        self.btn_export_json = tk.Button(export_frame, text="📄 JSON",
                                        command=lambda: self.export_results('json'),
                                        bg=self.colors['button'], fg=self.colors['text'],
                                        font=self.fonts['small'], relief='solid', bd=1,
                                        padx=15, pady=5, cursor='hand2', state='disabled')
        self.btn_export_json.pack(side='left', padx=(0, 5))

        self.btn_export_csv = tk.Button(export_frame, text="📊 CSV",
                                       command=lambda: self.export_results('csv'),
                                       bg=self.colors['button'], fg=self.colors['text'],
                                       font=self.fonts['small'], relief='solid', bd=1,
                                       padx=15, pady=5, cursor='hand2', state='disabled')
        self.btn_export_csv.pack(side='left')

        # Área de resultados con tabs
        notebook = ttk.Notebook(inner)
        notebook.pack(fill='both', expand=True)

        # Tab de resumen
        summary_frame = tk.Frame(notebook, bg=self.colors['bg'])
        notebook.add(summary_frame, text="📋 Summary")

        self.results_summary = scrolledtext.ScrolledText(summary_frame, wrap=tk.WORD,
                                                        font=self.fonts['code'],
                                                        bg=self.colors['bg'],
                                                        fg=self.colors['text'],
                                                        insertbackground=self.colors['bright'],
                                                        height=15)
        self.results_summary.pack(fill='both', expand=True, padx=5, pady=5)

        # Tab de detalles
        details_frame = tk.Frame(notebook, bg=self.colors['bg'])
        notebook.add(details_frame, text="🔍 Details")

        self.results_details = scrolledtext.ScrolledText(details_frame, wrap=tk.WORD,
                                                        font=self.fonts['small'],
                                                        bg=self.colors['bg'],
                                                        fg=self.colors['text'],
                                                        insertbackground=self.colors['bright'],
                                                        height=15)
        self.results_details.pack(fill='both', expand=True, padx=5, pady=5)

        # Tab de estadísticas
        stats_frame = tk.Frame(notebook, bg=self.colors['bg'])
        notebook.add(stats_frame, text="📈 Statistics")

        self.results_stats = scrolledtext.ScrolledText(stats_frame, wrap=tk.WORD,
                                                      font=self.fonts['code'],
                                                      bg=self.colors['bg'],
                                                      fg=self.colors['text'],
                                                      insertbackground=self.colors['bright'],
                                                      height=15)
        self.results_stats.pack(fill='both', expand=True, padx=5, pady=5)

        # Mensaje inicial
        initial_message = """🔮 MATRIX SCANNER ENTERPRISE - READY FOR DEPLOYMENT

📋 INSTRUCTIONS:
1. Select Primary Directory (A) and Secondary Directory (B)
2. Configure scanning options according to your needs
3. Click [START MATRIX SCAN] to begin comparison
4. Monitor progress and results in real-time
5. Export results when scan is complete

⚡ ENTERPRISE FEATURES:
• Optimized for millions of files with chunked processing
• Automatic data persistence with SQLite database
• Advanced comparison algorithms with similarity analysis
• Image duplicate detection with preview generation
• Real-time progress tracking and performance metrics
• Multiple export formats (JSON, CSV)
• Robust error handling and recovery mechanisms

🔮 Matrix Scanner Enterprise is ready for your command...
"""

        self.results_summary.insert('1.0', initial_message)
        self.results_summary.config(state='disabled')

    def create_footer(self, parent):
        """Crear footer"""
        footer = tk.Frame(parent, bg=self.colors['panel'], relief='solid', bd=2, height=80)
        footer.pack(fill='x')
        footer.pack_propagate(False)

        inner = tk.Frame(footer, bg=self.colors['panel'])
        inner.pack(fill='both', expand=True, padx=30, pady=20)

        # Estado izquierdo
        left = tk.Frame(inner, bg=self.colors['panel'])
        left.pack(side='left', fill='y')

        tk.Label(left, text="[STATUS]:", bg=self.colors['panel'],
                fg=self.colors['text'], font=self.fonts['small']).pack(anchor='w')

        self.detail_status = tk.Label(left, text="Matrix Scanner Enterprise Ready",
                                     bg=self.colors['panel'], fg=self.colors['bright'],
                                     font=self.fonts['normal'])
        self.detail_status.pack(anchor='w')

        # Centro - estadísticas
        center = tk.Frame(inner, bg=self.colors['panel'])
        center.pack(side='left', fill='both', expand=True, padx=(40, 40))

        self.stats_label = tk.Label(center, text="[AWAITING SCAN DATA]",
                                   bg=self.colors['panel'], fg=self.colors['blue'],
                                   font=self.fonts['normal'])
        self.stats_label.pack(expand=True)

        # Derecha - tiempo y versión
        right = tk.Frame(inner, bg=self.colors['panel'])
        right.pack(side='right', fill='y')

        tk.Label(right, text="[TIME]:", bg=self.colors['panel'],
                fg=self.colors['text'], font=self.fonts['small']).pack(anchor='e')

        self.time_label = tk.Label(right, text="00:00:00",
                                  bg=self.colors['panel'], fg=self.colors['bright'],
                                  font=self.fonts['normal'])
        self.time_label.pack(anchor='e')

        tk.Label(right, text="v1.0.0", bg=self.colors['panel'],
                fg=self.colors['dim'], font=self.fonts['small']).pack(anchor='e', pady=(5, 0))

        # Iniciar actualización de tiempo
        self.update_time()

    def update_time(self):
        """Actualizar tiempo en footer"""
        if hasattr(self, 'time_label'):
            current_time = datetime.now().strftime('%H:%M:%S')
            self.time_label.config(text=current_time)
            self.root.after(1000, self.update_time)

    def start_scan(self):
        """Iniciar escaneo"""
        if self.on_start_scan:
            self.on_start_scan()

    def abort_scan(self):
        """Abortar escaneo"""
        if self.on_abort_scan:
            self.on_abort_scan()

    def export_results(self, format_type):
        """Exportar resultados"""
        if self.on_export_results:
            self.on_export_results(format_type)

    def update_progress(self, message, percent):
        """Actualizar progreso thread-safe"""
        self.update_queue.put(lambda: self.phase_text.set(message))
        self.update_queue.put(lambda: self.progress_var.set(percent))
        self.update_queue.put(lambda: self.progress_percent.config(text=f"{percent:.0f}%"))

    def set_scanning_state(self, scanning):
        """Configurar estado de escaneo"""
        self.scanning = scanning

        if scanning:
            self.btn_start.config(state='disabled', text="🔄 [SCANNING...]")
            self.btn_abort.config(state='normal')
            self.btn_export_json.config(state='disabled')
            self.btn_export_csv.config(state='disabled')
        else:
            self.btn_start.config(state='normal', text="🚀 [START MATRIX SCAN]")
            self.btn_abort.config(state='disabled')
            self.btn_export_json.config(state='normal')
            self.btn_export_csv.config(state='normal')

    def display_results(self, results):
        """Mostrar resultados en la interfaz"""
        if not results:
            return

        # Guardar resultados originales si es la primera vez
        if not hasattr(self, 'original_results') or not self.original_results:
            self.original_results = results.copy()

        # Actualizar contador
        stats = results.get('stats', {})
        counter_text = (f"Common:{stats.get('total_common', 0):,} | "
                       f"Diff:{stats.get('total_different', 0):,} | "
                       f"OnlyA:{stats.get('total_only_a', 0):,} | "
                       f"OnlyB:{stats.get('total_only_b', 0):,} | "
                       f"Dup:{stats.get('total_duplicates', 0):,}")

        self.results_counter.config(text=counter_text)

        # Mostrar resumen
        self.update_results_summary(results)

        # Mostrar detalles con vista previa
        self.update_results_details_with_preview(results)

        # Mostrar estadísticas
        self.update_results_stats(results)

    def update_results_summary(self, results):
        """Actualizar resumen de resultados"""
        stats = results.get('stats', {})

        summary = f"""🔮 MATRIX SCAN RESULTS SUMMARY
{'='*70}

📊 COMPARISON STATISTICS:
• Common Files (Identical): {stats.get('total_common', 0):,}
• Different Files: {stats.get('total_different', 0):,}
• Files Only in A: {stats.get('total_only_a', 0):,}
• Files Only in B: {stats.get('total_only_b', 0):,}
• Image Duplicates: {stats.get('total_duplicates', 0):,}

🔍 SIMILARITY ANALYSIS:
• Average Similarity: {stats.get('similarity_distribution', {}).get('average', 0)*100:.1f}%
• Similarity Range: {stats.get('similarity_distribution', {}).get('min', 0)*100:.1f}% - {stats.get('similarity_distribution', {}).get('max', 0)*100:.1f}%

💾 DATA PERSISTENCE:
• Session ID: {self.current_session_id or 'N/A'}
• All data saved to enterprise database
• Export options available in multiple formats

✅ MATRIX SCAN COMPLETED SUCCESSFULLY
"""

        self.results_summary.config(state='normal')
        self.results_summary.delete('1.0', tk.END)
        self.results_summary.insert('1.0', summary)
        self.results_summary.config(state='disabled')

    def update_results_details(self, results):
        """Actualizar detalles de resultados"""
        details = "🔮 DETAILED SCAN RESULTS\n" + "="*50 + "\n\n"

        # Archivos comunes
        common_files = results.get('common_files', [])
        if common_files:
            details += f"📁 COMMON FILES ({len(common_files):,}):\n"
            for i, item in enumerate(common_files[:10]):  # Mostrar solo los primeros 10
                file_a = item.get('file_a', {})
                details += f"  {i+1:3d}. {file_a.get('rel_path', 'N/A')}\n"
            if len(common_files) > 10:
                details += f"  ... and {len(common_files) - 10:,} more files\n"
            details += "\n"

        # Archivos diferentes
        different_files = results.get('different_files', [])
        if different_files:
            details += f"🔄 DIFFERENT FILES ({len(different_files):,}):\n"
            for i, item in enumerate(different_files[:10]):
                file_a = item.get('file_a', {})
                differences = item.get('differences', {})
                details += f"  {i+1:3d}. {file_a.get('rel_path', 'N/A')} - {', '.join(differences.get('types', []))}\n"
            if len(different_files) > 10:
                details += f"  ... and {len(different_files) - 10:,} more files\n"
            details += "\n"

        # Duplicados de imágenes
        duplicates = results.get('image_duplicates', [])
        if duplicates:
            details += f"🖼️ IMAGE DUPLICATES ({len(duplicates):,}):\n"
            for i, item in enumerate(duplicates[:10]):
                img_a = item.get('image_a', {})
                img_b = item.get('image_b', {})
                similarity = item.get('similarity_percent', 'N/A')
                details += f"  {i+1:3d}. {img_a.get('name', 'N/A')} ↔ {img_b.get('name', 'N/A')} ({similarity})\n"
            if len(duplicates) > 10:
                details += f"  ... and {len(duplicates) - 10:,} more duplicates\n"

        self.results_details.config(state='normal')
        self.results_details.delete('1.0', tk.END)
        self.results_details.insert('1.0', details)
        self.results_details.config(state='disabled')

    def update_results_details_with_preview(self, results):
        """Actualizar detalles de resultados con vista previa"""
        # Limpiar contenido anterior
        self.results_details.config(state='normal')
        self.results_details.delete('1.0', tk.END)

        # Crear contenido con botones de vista previa
        details = "🔮 DETAILED SCAN RESULTS WITH PREVIEW\n" + "="*60 + "\n\n"

        # Archivos comunes
        common_files = results.get('common_files', [])
        if common_files:
            details += f"📁 COMMON FILES ({len(common_files):,}):\n"
            self.results_details.insert('end', details)

            for i, item in enumerate(common_files[:20]):  # Mostrar primeros 20
                file_a = item.get('file_a', {})
                file_name = file_a.get('rel_path', 'N/A')

                # Insertar información del archivo
                file_info = f"  {i+1:3d}. {file_name}\n"
                self.results_details.insert('end', file_info)

                # Agregar botón de vista previa si está habilitado
                if self.enable_preview.get() and self._is_previewable_file(file_a):
                    self.results_details.insert('end', "       ")

                    # Crear botón de vista previa
                    preview_btn = tk.Button(self.results_details, text="👁️ Preview",
                                           command=lambda f=file_a: self._show_file_preview(f),
                                           bg=self.colors['button'], fg=self.colors['cyan'],
                                           font=self.fonts['small'], padx=10, pady=2)

                    self.results_details.window_create('end', window=preview_btn)
                    self.results_details.insert('end', "\n")
                else:
                    self.results_details.insert('end', "")

            if len(common_files) > 20:
                self.results_details.insert('end', f"  ... and {len(common_files) - 20:,} more files\n")
            self.results_details.insert('end', "\n")

        # Archivos diferentes
        different_files = results.get('different_files', [])
        if different_files:
            self.results_details.insert('end', f"🔄 DIFFERENT FILES ({len(different_files):,}):\n")

            for i, item in enumerate(different_files[:20]):
                file_a = item.get('file_a', {})
                differences = item.get('differences', {})
                file_name = file_a.get('rel_path', 'N/A')
                diff_types = ', '.join(differences.get('types', []))

                file_info = f"  {i+1:3d}. {file_name} - {diff_types}\n"
                self.results_details.insert('end', file_info)

                # Botón de vista previa
                if self.enable_preview.get() and self._is_previewable_file(file_a):
                    self.results_details.insert('end', "       ")

                    preview_btn = tk.Button(self.results_details, text="👁️ Preview A",
                                           command=lambda f=file_a: self._show_file_preview(f),
                                           bg=self.colors['button'], fg=self.colors['cyan'],
                                           font=self.fonts['small'], padx=8, pady=2)

                    self.results_details.window_create('end', window=preview_btn)

                    # Botón para archivo B si existe
                    file_b = item.get('file_b', {})
                    if file_b and self._is_previewable_file(file_b):
                        self.results_details.insert('end', " ")

                        preview_btn_b = tk.Button(self.results_details, text="👁️ Preview B",
                                                 command=lambda f=file_b: self._show_file_preview(f),
                                                 bg=self.colors['button'], fg=self.colors['yellow'],
                                                 font=self.fonts['small'], padx=8, pady=2)

                        self.results_details.window_create('end', window=preview_btn_b)

                    self.results_details.insert('end', "\n")

            if len(different_files) > 20:
                self.results_details.insert('end', f"  ... and {len(different_files) - 20:,} more files\n")
            self.results_details.insert('end', "\n")

        # Duplicados de imágenes
        duplicates = results.get('image_duplicates', [])
        if duplicates:
            self.results_details.insert('end', f"🖼️ IMAGE DUPLICATES ({len(duplicates):,}):\n")

            for i, item in enumerate(duplicates[:15]):  # Mostrar primeros 15
                img_a = item.get('image_a', {})
                img_b = item.get('image_b', {})
                similarity = item.get('similarity_percent', 'N/A')

                duplicate_info = f"  {i+1:3d}. {img_a.get('name', 'N/A')} ↔ {img_b.get('name', 'N/A')} ({similarity})\n"
                self.results_details.insert('end', duplicate_info)

                # Botones de vista previa para duplicados
                if self.enable_preview.get():
                    self.results_details.insert('end', "       ")

                    # Botón para imagen A
                    preview_btn_a = tk.Button(self.results_details, text="👁️ Image A",
                                             command=lambda f=img_a: self._show_file_preview(f),
                                             bg=self.colors['button'], fg=self.colors['cyan'],
                                             font=self.fonts['small'], padx=8, pady=2)

                    self.results_details.window_create('end', window=preview_btn_a)
                    self.results_details.insert('end', " ")

                    # Botón para imagen B
                    preview_btn_b = tk.Button(self.results_details, text="👁️ Image B",
                                             command=lambda f=img_b: self._show_file_preview(f),
                                             bg=self.colors['button'], fg=self.colors['yellow'],
                                             font=self.fonts['small'], padx=8, pady=2)

                    self.results_details.window_create('end', window=preview_btn_b)

                    # Botón de comparación lado a lado
                    compare_btn = tk.Button(self.results_details, text="🔍 Compare",
                                           command=lambda a=img_a, b=img_b: self._show_comparison_preview(a, b),
                                           bg=self.colors['button'], fg=self.colors['bright'],
                                           font=self.fonts['small'], padx=8, pady=2)

                    self.results_details.insert('end', " ")
                    self.results_details.window_create('end', window=compare_btn)
                    self.results_details.insert('end', "\n")

            if len(duplicates) > 15:
                self.results_details.insert('end', f"  ... and {len(duplicates) - 15:,} more duplicates\n")

        self.results_details.config(state='disabled')

    def _is_previewable_file(self, file_info):
        """Verificar si archivo es previsualizable"""
        if not file_info:
            return False

        extension = file_info.get('extension', '').lower()

        # Extensiones previsualizable
        previewable_extensions = {
            # Imágenes
            '.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.tif', '.webp', '.svg', '.ico',
            # Videos
            '.mp4', '.avi', '.mkv', '.mov', '.wmv', '.flv', '.webm', '.m4v', '.3gp',
            # Documentos de texto
            '.txt', '.log', '.md', '.py', '.js', '.html', '.css', '.json', '.xml', '.csv'
        }

        return extension in previewable_extensions

    def _show_file_preview(self, file_info):
        """Mostrar vista previa de archivo"""
        try:
            from ui.preview_manager import MatrixPreviewManager

            if not hasattr(self, 'preview_manager'):
                self.preview_manager = MatrixPreviewManager(self.config)

            preview_window = self.preview_manager.create_preview_window(file_info, self.root)

            if preview_window:
                print(f"✅ Preview opened for: {file_info.get('name', 'unknown')}")
            else:
                messagebox.showwarning("Preview Error", "Could not create preview for this file")

        except Exception as e:
            error_msg = f"Error showing preview: {str(e)}"
            print(f"🔴 {error_msg}")
            messagebox.showerror("Preview Error", error_msg)

    def _show_comparison_preview(self, file_a, file_b):
        """Mostrar vista previa de comparación lado a lado"""
        try:
            # Crear ventana de comparación
            compare_window = tk.Toplevel(self.root)
            compare_window.title("🔍 Matrix File Comparison")
            compare_window.geometry("1200x700")
            compare_window.configure(bg=self.colors['bg'])

            # Header
            header = tk.Label(compare_window, text="🔍 MATRIX FILE COMPARISON",
                             bg=self.colors['bg'], fg=self.colors['bright'],
                             font=self.fonts['subtitle'])
            header.pack(pady=10)

            # Frame principal
            main_frame = tk.Frame(compare_window, bg=self.colors['bg'])
            main_frame.pack(fill='both', expand=True, padx=10, pady=10)

            # Lado A
            left_frame = tk.Frame(main_frame, bg=self.colors['card'], relief='solid', bd=2)
            left_frame.pack(side='left', fill='both', expand=True, padx=(0, 5))

            tk.Label(left_frame, text=f"📄 FILE A: {file_a.get('name', 'N/A')}",
                    bg=self.colors['card'], fg=self.colors['cyan'],
                    font=self.fonts['normal']).pack(pady=10)

            # Lado B
            right_frame = tk.Frame(main_frame, bg=self.colors['card'], relief='solid', bd=2)
            right_frame.pack(side='right', fill='both', expand=True, padx=(5, 0))

            tk.Label(right_frame, text=f"📄 FILE B: {file_b.get('name', 'N/A')}",
                    bg=self.colors['card'], fg=self.colors['yellow'],
                    font=self.fonts['normal']).pack(pady=10)

            # Crear vistas previas en cada lado
            self._create_embedded_preview(left_frame, file_a)
            self._create_embedded_preview(right_frame, file_b)

            # Botón cerrar
            close_btn = tk.Button(compare_window, text="🚀 [CLOSE COMPARISON]",
                                 command=compare_window.destroy,
                                 bg=self.colors['button'], fg=self.colors['bright'],
                                 font=self.fonts['normal'], padx=20, pady=10)
            close_btn.pack(pady=10)

        except Exception as e:
            error_msg = f"Error showing comparison: {str(e)}"
            print(f"🔴 {error_msg}")
            messagebox.showerror("Comparison Error", error_msg)

    def _create_embedded_preview(self, parent, file_info):
        """Crear vista previa embebida"""
        try:
            from ui.preview_manager import MatrixPreviewManager

            if not hasattr(self, 'preview_manager'):
                self.preview_manager = MatrixPreviewManager(self.config)

            file_path = Path(file_info.get('full_path', ''))

            if not file_path.exists():
                tk.Label(parent, text="❌ File not found",
                        bg=self.colors['card'], fg=self.colors['red'],
                        font=self.fonts['normal']).pack(expand=True)
                return

            extension = file_path.suffix.lower()

            # Vista previa según tipo de archivo
            if extension in {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.webp'}:
                self._create_embedded_image_preview(parent, file_path)
            else:
                # Información del archivo
                info_text = f"Size: {file_info.get('size_formatted', 'N/A')}\n"
                info_text += f"Modified: {file_info.get('modified_str', 'N/A')}\n"
                info_text += f"Type: {extension.upper() if extension else 'No extension'}"

                tk.Label(parent, text=info_text,
                        bg=self.colors['card'], fg=self.colors['text'],
                        font=self.fonts['small'], justify='left').pack(expand=True)

        except Exception as e:
            print(f"⚠️ Error creating embedded preview: {e}")
            tk.Label(parent, text="❌ Preview error",
                    bg=self.colors['card'], fg=self.colors['red'],
                    font=self.fonts['normal']).pack(expand=True)

    def _create_embedded_image_preview(self, parent, file_path):
        """Crear vista previa de imagen embebida"""
        try:
            from PIL import Image, ImageTk

            with Image.open(file_path) as img:
                # Redimensionar para vista previa
                max_size = (400, 300)
                img.thumbnail(max_size, Image.Resampling.LANCZOS)

                # Convertir para Tkinter
                photo = ImageTk.PhotoImage(img)

                # Mostrar imagen
                img_label = tk.Label(parent, image=photo, bg=self.colors['card'])
                img_label.image = photo  # Mantener referencia
                img_label.pack(expand=True, pady=10)

                # Información de la imagen
                info_text = f"Resolution: {img.size[0]}x{img.size[1]}"
                tk.Label(parent, text=info_text,
                        bg=self.colors['card'], fg=self.colors['text'],
                        font=self.fonts['small']).pack(pady=5)

        except Exception as e:
            print(f"⚠️ Error creating embedded image preview: {e}")
            tk.Label(parent, text="❌ Image preview error",
                    bg=self.colors['card'], fg=self.colors['red'],
                    font=self.fonts['normal']).pack(expand=True)

    def update_results_stats(self, results):
        """Actualizar estadísticas de resultados"""
        stats = results.get('stats', {})

        stats_text = f"""🔮 MATRIX SCAN STATISTICS
{'='*50}

📊 FILE TYPE ANALYSIS:
"""

        file_types = stats.get('file_type_analysis', {})
        if file_types:
            for ext, data in sorted(file_types.items(), key=lambda x: x[1]['count'], reverse=True)[:15]:
                ext_display = ext if ext else 'no_extension'
                count = data['count']
                size_mb = data['total_size'] / 1024 / 1024
                stats_text += f"  {ext_display:<12} {count:>8,} files  {size_mb:>10.2f} MB\n"

        stats_text += f"""

📈 PERFORMANCE METRICS:
• Files per Second: {stats.get('files_per_second', 0):.1f}
• Throughput: {stats.get('throughput', 'N/A')}
• Memory Peak: {stats.get('memory_peak_mb', 0):.1f} MB
• Total Processing Time: {stats.get('elapsed_time', 0):.2f} seconds

🔍 SIMILARITY DISTRIBUTION:
• Average: {stats.get('similarity_distribution', {}).get('average', 0)*100:.1f}%
• Minimum: {stats.get('similarity_distribution', {}).get('min', 0)*100:.1f}%
• Maximum: {stats.get('similarity_distribution', {}).get('max', 0)*100:.1f}%
• Total Comparisons: {stats.get('similarity_distribution', {}).get('count', 0):,}
"""

        self.results_stats.config(state='normal')
        self.results_stats.delete('1.0', tk.END)
        self.results_stats.insert('1.0', stats_text)
        self.results_stats.config(state='disabled')

    def apply_filters(self):
        """Aplicar filtros a los resultados actuales"""
        if not hasattr(self, 'original_results') or not self.original_results:
            messagebox.showwarning("Matrix Scanner Enterprise", "No scan results to filter")
            return

        try:
            # Importar sistema de filtros
            from core.advanced_filters import MatrixAdvancedFilters

            filters = MatrixAdvancedFilters(self.config)

            # Crear configuración de filtros
            filter_config = self._get_current_filter_config()

            # Crear criterios
            criteria = filters.create_filter_criteria(filter_config)

            # Aplicar filtros
            filtered_results = filters.apply_comparison_filters(self.original_results, criteria)

            # Mostrar resultados filtrados
            self.display_results(filtered_results)

            # Actualizar estado
            total_filtered = (len(filtered_results['common_files']) +
                            len(filtered_results['different_files']) +
                            len(filtered_results['only_in_a']) +
                            len(filtered_results['only_in_b']))

            self.filter_status_label.config(
                text=f"Filters applied - {total_filtered:,} files shown",
                fg=self.colors['bright']
            )

            print(f"✅ Filters applied - showing {total_filtered:,} files")

        except Exception as e:
            error_msg = f"Error applying filters: {str(e)}"
            print(f"🔴 {error_msg}")
            messagebox.showerror("Filter Error", error_msg)

    def clear_filters(self):
        """Limpiar todos los filtros"""
        try:
            # Resetear variables de filtro
            self.filter_images_only.set(False)
            self.filter_videos_only.set(False)
            self.filter_documents_only.set(False)
            self.filter_large_files.set(False)
            self.filter_recent_files.set(False)
            self.filter_identical_only.set(False)
            self.filter_different_only.set(False)
            self.filter_unique_only.set(False)
            self.filter_duplicates_only.set(False)

            # Resetear rangos
            self.size_min_var.set("0")
            self.size_max_var.set("")
            self.similarity_min_var.set("0")
            self.similarity_max_var.set("100")

            # Mostrar resultados originales
            if hasattr(self, 'original_results') and self.original_results:
                self.display_results(self.original_results)

            # Actualizar estado
            self.filter_status_label.config(
                text="No filters applied",
                fg=self.colors['dim']
            )

            print("✅ Filters cleared")

        except Exception as e:
            print(f"⚠️ Error clearing filters: {e}")

    def show_smart_filters(self):
        """Mostrar filtros inteligentes"""
        if not hasattr(self, 'original_results') or not self.original_results:
            messagebox.showwarning("Matrix Scanner Enterprise", "No scan results for smart filters")
            return

        try:
            from core.advanced_filters import MatrixAdvancedFilters

            filters = MatrixAdvancedFilters(self.config)
            smart_filters = filters.create_smart_filters(self.original_results)

            if not smart_filters:
                messagebox.showinfo("Smart Filters", "No smart filters available for current results")
                return

            # Crear ventana de filtros inteligentes
            self._create_smart_filters_window(smart_filters)

        except Exception as e:
            error_msg = f"Error creating smart filters: {str(e)}"
            print(f"🔴 {error_msg}")
            messagebox.showerror("Smart Filters Error", error_msg)

    def _get_current_filter_config(self):
        """Obtener configuración actual de filtros"""
        config = {'predefined': [], 'custom': {}}

        # Filtros predefinidos
        if self.filter_images_only.get():
            config['predefined'].append('images_only')
        if self.filter_videos_only.get():
            config['predefined'].append('videos_only')
        if self.filter_documents_only.get():
            config['predefined'].append('documents_only')
        if self.filter_large_files.get():
            config['predefined'].append('large_files')
        if self.filter_recent_files.get():
            config['predefined'].append('recent_files')

        # Filtros personalizados
        try:
            size_min = float(self.size_min_var.get()) if self.size_min_var.get() else None
            if size_min and size_min > 0:
                config['custom']['size_min_mb'] = size_min
        except ValueError:
            pass

        try:
            size_max = float(self.size_max_var.get()) if self.size_max_var.get() else None
            if size_max and size_max > 0:
                config['custom']['size_max_mb'] = size_max
        except ValueError:
            pass

        try:
            similarity_min = float(self.similarity_min_var.get()) / 100 if self.similarity_min_var.get() else None
            if similarity_min is not None:
                config['custom']['similarity_min'] = similarity_min
        except ValueError:
            pass

        try:
            similarity_max = float(self.similarity_max_var.get()) / 100 if self.similarity_max_var.get() else None
            if similarity_max is not None:
                config['custom']['similarity_max'] = similarity_max
        except ValueError:
            pass

        return config

    def _create_smart_filters_window(self, smart_filters):
        """Crear ventana de filtros inteligentes"""
        smart_window = tk.Toplevel(self.root)
        smart_window.title("🧠 Matrix Smart Filters")
        smart_window.geometry("600x500")
        smart_window.configure(bg=self.colors['bg'])

        # Header
        header = tk.Label(smart_window, text="🧠 SMART FILTERS DETECTED",
                         bg=self.colors['bg'], fg=self.colors['bright'],
                         font=self.fonts['subtitle'])
        header.pack(pady=20)

        # Lista de filtros
        filters_frame = tk.Frame(smart_window, bg=self.colors['bg'])
        filters_frame.pack(fill='both', expand=True, padx=20, pady=10)

        for i, filter_info in enumerate(smart_filters):
            filter_frame = tk.Frame(filters_frame, bg=self.colors['card'], relief='solid', bd=1)
            filter_frame.pack(fill='x', pady=5)

            # Información del filtro
            info_frame = tk.Frame(filter_frame, bg=self.colors['card'])
            info_frame.pack(fill='x', padx=15, pady=10)

            name_label = tk.Label(info_frame, text=filter_info['name'],
                                 bg=self.colors['card'], fg=self.colors['bright'],
                                 font=self.fonts['normal'])
            name_label.pack(anchor='w')

            desc_label = tk.Label(info_frame, text=filter_info['description'],
                                 bg=self.colors['card'], fg=self.colors['text'],
                                 font=self.fonts['small'])
            desc_label.pack(anchor='w', pady=(2, 0))

            # Botón aplicar
            apply_btn = tk.Button(info_frame, text="🔍 Apply",
                                 command=lambda f=filter_info: self._apply_smart_filter(f, smart_window),
                                 bg=self.colors['button'], fg=self.colors['bright'],
                                 font=self.fonts['small'], padx=15, pady=5)
            apply_btn.pack(anchor='e', pady=(5, 0))

        # Botón cerrar
        close_btn = tk.Button(smart_window, text="🚀 [CLOSE]",
                             command=smart_window.destroy,
                             bg=self.colors['button'], fg=self.colors['bright'],
                             font=self.fonts['normal'], padx=20, pady=10)
        close_btn.pack(pady=20)

    def _apply_smart_filter(self, filter_info, window):
        """Aplicar filtro inteligente"""
        try:
            from core.advanced_filters import MatrixAdvancedFilters

            filters = MatrixAdvancedFilters(self.config)
            criteria = filter_info['criteria']

            # Aplicar filtro
            filtered_results = filters.apply_comparison_filters(self.original_results, criteria)

            # Mostrar resultados
            self.display_results(filtered_results)

            # Actualizar estado
            self.filter_status_label.config(
                text=f"Smart filter applied: {filter_info['name']}",
                fg=self.colors['bright']
            )

            # Cerrar ventana
            window.destroy()

            print(f"✅ Smart filter applied: {filter_info['name']}")

        except Exception as e:
            error_msg = f"Error applying smart filter: {str(e)}"
            print(f"🔴 {error_msg}")
            messagebox.showerror("Smart Filter Error", error_msg)
    
    def create_checkbox(self, parent, var, text):
        """Crear checkbox optimizado"""
        cb = tk.Checkbutton(parent, text=text, variable=var,
                           bg=self.colors['card'], fg=self.colors['text'],
                           font=self.fonts['normal'], 
                           activebackground=self.colors['card'],
                           activeforeground=self.colors['bright'], 
                           selectcolor=self.colors['bg'],
                           relief='flat', bd=0)
        cb.pack(anchor='w', pady=4)
        return cb
    
    def select_directory(self, dir_type):
        """Seleccionar directorio con validación mejorada"""
        directory = filedialog.askdirectory(
            title=f"Select Directory {dir_type} for Matrix Enterprise Comparison",
            initialdir=str(Path.home())
        )
        
        if directory:
            if dir_type == 'A':
                self.dir_a.set(directory)
            else:
                self.dir_b.set(directory)
            
            self.status_text.set(f"DIRECTORY {dir_type} LOADED: {Path(directory).name}")
            self.validate_directory(dir_type, directory)
    
    def validate_directory(self, dir_type, directory):
        """Validar directorio en tiempo real"""
        info_label = getattr(self, f'info_{dir_type.lower()}')
        
        if not directory:
            info_label.config(text="No directory selected", fg=self.colors['dim'])
            return False
        
        try:
            dir_path = Path(directory)
            if not dir_path.exists():
                info_label.config(text="❌ Directory does not exist", fg=self.colors['error'])
                return False
            
            if not dir_path.is_dir():
                info_label.config(text="❌ Path is not a directory", fg=self.colors['error'])
                return False
            
            # Contar archivos rápidamente
            try:
                items = list(dir_path.iterdir())
                files = sum(1 for item in items if item.is_file())
                dirs = sum(1 for item in items if item.is_dir())
                
                info_text = f"✅ {files:,} files, {dirs:,} directories"
                info_label.config(text=info_text, fg=self.colors['success'])
                return True
                
            except PermissionError:
                info_label.config(text="⚠️ Permission denied", fg=self.colors['warning'])
                return False
                
        except Exception as e:
            info_text = f"⚠️ Error: {str(e)[:50]}..."
            info_label.config(text=info_text, fg=self.colors['warning'])
            return False
    
    def start_matrix_effects(self):
        """Iniciar efectos Matrix"""
        if self.config.ui.animations:
            self.update_matrix_code()
            self.animate_icons()
    
    def update_matrix_code(self):
        """Actualizar código Matrix animado"""
        if self.config.ui.animations:
            matrix_chars = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz!@#$%^&*()_+-=[]{}|;:,.<>?"
            code = ''.join(random.choice(matrix_chars) for _ in range(8))
            self.matrix_code.set(f"[{code}]")
            self.root.after(self.config.ui.animation_speed // 2, self.update_matrix_code)
    
    def animate_icons(self):
        """Animar iconos si está habilitado"""
        if self.animated_icons.get() and self.config.ui.animations:
            # Iconos animados
            icons = {
                'matrix': ['🔮', '💎', '🔮', '💎'],
                'folder': ['📁', '📂', '📁', '📂']
            }
            
            frame = int(time.time()) % 4
            
            # Animar iconos del título
            matrix_icon = icons['matrix'][frame]
            self.title_icon1.config(text=matrix_icon)
            self.title_icon2.config(text=matrix_icon)
            
            # Animar icono de estado si no está escaneando
            if not self.scanning:
                self.status_icon.config(text=matrix_icon)
            
            # Animar icono de directorio
            folder_icon = icons['folder'][frame]
            self.dir_icon.config(text=folder_icon)
            
            self.root.after(self.config.ui.animation_speed, self.animate_icons)
    
    def process_updates(self):
        """Procesar actualizaciones de la cola thread-safe"""
        try:
            while True:
                task = self.update_queue.get_nowait()
                task()
        except queue.Empty:
            pass
        finally:
            self.root.after(100, self.process_updates)
    
    def on_closing(self):
        """Manejar cierre de ventana"""
        if self.scanning:
            if messagebox.askokcancel("Matrix Scanner Enterprise", 
                                    "Scan in progress. Do you want to abort and exit?"):
                if self.on_abort_scan:
                    self.on_abort_scan()
                self.root.destroy()
        else:
            self.root.destroy()
    
    def run(self):
        """Ejecutar interfaz Matrix Enterprise"""
        self.root.mainloop()

if __name__ == "__main__":
    # Test de la interfaz
    try:
        from config.settings import get_config
    except ImportError:
        import sys
        from pathlib import Path
        sys.path.insert(0, str(Path(__file__).parent.parent))
        from config.settings import get_config

    config = get_config()
    interface = MatrixInterface(config)
    
    print("🔮 Testing Matrix Interface...")
    print("✅ Interface created successfully")
    
    # Ejecutar interfaz
    interface.run()
