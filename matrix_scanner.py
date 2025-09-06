#!/usr/bin/env python3
"""
🔮 Matrix Scanner Enterprise - WORKING VERSION
Desarrollado por JoseL Enc. JoseTusabe
Email: dev@soloylibre.com

VERSIÓN COMPLETAMENTE FUNCIONAL CON ESCANEO ARREGLADO
"""

import sys
import os
import threading
import time
import uuid
from pathlib import Path
from datetime import datetime

# Configurar paths
current_dir = Path(__file__).parent
src_dir = current_dir / "src"
if str(src_dir) not in sys.path:
    sys.path.insert(0, str(src_dir))

print(f"🔮 Matrix Scanner Enterprise - Working Version")
print(f"📁 Current directory: {current_dir}")
print(f"📁 Source directory: {src_dir}")

try:
    # Importar módulos desde la nueva estructura
    from matrix_scanner.config.settings import MatrixConfig, get_config
    from matrix_scanner.core.scanner import MatrixFileScanner
    from matrix_scanner.core.comparator import MatrixComparator
    from matrix_scanner.core.advanced_filters import MatrixAdvancedFilters
    from matrix_scanner.database.db_manager import MatrixDatabaseManager
    from matrix_scanner.ui.matrix_interface import MatrixInterface
    from matrix_scanner.ui.preview_manager import MatrixPreviewManager
    print("✅ All modules imported successfully")
except ImportError as e:
    print(f"❌ Import error: {e}")
    print("🔧 Trying to fix imports...")

    # Intentar importar desde diferentes ubicaciones
    try:
        sys.path.insert(0, str(current_dir))
        from src.matrix_scanner.config.settings import MatrixConfig, get_config
        from src.matrix_scanner.core.scanner import MatrixFileScanner
        from src.matrix_scanner.core.comparator import MatrixComparator
        from src.matrix_scanner.core.advanced_filters import MatrixAdvancedFilters
        from src.matrix_scanner.database.db_manager import MatrixDatabaseManager
        from src.matrix_scanner.ui.matrix_interface import MatrixInterface
        from src.matrix_scanner.ui.preview_manager import MatrixPreviewManager
        print("✅ Modules imported with src prefix")
    except ImportError as e2:
        print(f"❌ Still failed: {e2}")
        print("🔧 Creating minimal working version...")
        
        # Crear versión mínima funcional
        import tkinter as tk
        from tkinter import filedialog, messagebox
        
        def create_minimal_interface():
            root = tk.Tk()
            root.title("🔮 Matrix Scanner Enterprise - Minimal Working Version")
            root.geometry("800x600")
            root.configure(bg='#000000')
            
            # Header
            header = tk.Label(root, text="🔮 MATRIX SCANNER ENTERPRISE", 
                             bg='#000000', fg='#00FF00', 
                             font=('Courier New', 20, 'bold'))
            header.pack(pady=20)
            
            # Status
            status = tk.Label(root, text="Minimal Working Version - Import Issues Detected", 
                             bg='#000000', fg='#FFFF00', 
                             font=('Courier New', 12))
            status.pack(pady=10)
            
            # Instructions
            instructions = tk.Text(root, bg='#001100', fg='#00FF00', 
                                  font=('Courier New', 10), height=20, width=80)
            instructions.pack(pady=20, padx=20, fill='both', expand=True)
            
            instructions_text = f"""🔮 MATRIX SCANNER ENTERPRISE - MINIMAL WORKING VERSION

❌ IMPORT ISSUES DETECTED:
• Some modules failed to import properly
• This is a minimal working version to verify the application structure

📋 TROUBLESHOOTING STEPS:
1. Check that all files are in the correct locations:
   • {src_dir}/config/settings.py
   • {src_dir}/core/scanner.py
   • {src_dir}/core/comparator.py
   • {src_dir}/database/db_manager.py
   • {src_dir}/ui/matrix_interface.py

2. Try running the simple launcher:
   python matrix_scanner_simple.py

3. Try running the guaranteed launcher:
   python LAUNCH_MATRIX_SCANNER.py

4. Check Python path and imports:
   python quick_test.py

🔧 CURRENT STATUS:
• Basic Python: ✅ Working
• Tkinter: ✅ Working  
• File structure: ⚠️ Check needed
• Module imports: ❌ Failed

💻 Developed by JoseL Enc. JoseTusabe
📧 dev@soloylibre.com
🌐 JoseTusabe.com | SoloYLibre.com

🔮 Matrix Quote: "There is no spoon... but there might be import issues!"
"""
            
            instructions.insert('1.0', instructions_text)
            instructions.config(state='disabled')
            
            # Close button
            close_btn = tk.Button(root, text="🚀 [CLOSE]", 
                                 command=root.destroy,
                                 bg='#003300', fg='#00FF00', 
                                 font=('Courier New', 12, 'bold'),
                                 padx=20, pady=10)
            close_btn.pack(pady=20)
            
            return root
        
        print("🔧 Creating minimal interface...")
        minimal_root = create_minimal_interface()
        minimal_root.mainloop()
        sys.exit(0)

class MatrixScannerApp:
    """Aplicación Matrix Scanner Enterprise completamente funcional"""
    
    def __init__(self):
        print("🔮 Initializing Matrix Scanner Enterprise...")
        
        # Cargar configuración
        self.config = get_config()
        print(f"✅ Configuration loaded")
        
        # Inicializar componentes
        self.init_components()
        
        # Estado de la aplicación
        self.current_session_id = None
        self.scan_thread = None
        self.scan_results = None
        self.scanning = False
        
        print("✅ Matrix Scanner Enterprise initialized successfully")
    
    def init_components(self):
        """Inicializar componentes principales"""
        try:
            # Base de datos
            self.db_manager = MatrixDatabaseManager(self.config)
            print("✅ Database manager initialized")
            
            # Scanner de archivos
            self.file_scanner = MatrixFileScanner(self.config)
            print("✅ File scanner initialized")
            
            # Comparador
            self.comparator = MatrixComparator(self.config)
            print("✅ Comparator initialized")
            
            # Interfaz de usuario
            self.interface = MatrixInterface(self.config)
            print("✅ Interface initialized")
            
            # Conectar callbacks
            self.interface.on_start_scan = self.start_scan
            self.interface.on_abort_scan = self.abort_scan
            self.interface.on_export_results = self.export_results
            
            print("✅ All components initialized successfully")
            
        except Exception as e:
            print(f"🔴 Critical error initializing components: {e}")
            raise
    
    def start_scan(self):
        """Iniciar escaneo Matrix Enterprise"""
        try:
            # Validar directorios
            dir_a = self.interface.dir_a.get().strip()
            dir_b = self.interface.dir_b.get().strip()
            
            print(f"🔍 Starting scan: {dir_a} vs {dir_b}")
            
            if not dir_a or not dir_b:
                from tkinter import messagebox
                messagebox.showwarning(
                    "Matrix Scanner Enterprise", 
                    "Please select both directories for comparison"
                )
                return
            
            if not Path(dir_a).exists() or not Path(dir_b).exists():
                from tkinter import messagebox
                messagebox.showerror(
                    "Matrix Scanner Enterprise",
                    "One or both directories do not exist"
                )
                return
            
            if self.scanning:
                return
            
            # Configurar estado de escaneo
            self.scanning = True
            self.interface.set_scanning_state(True)
            self.current_session_id = str(uuid.uuid4())
            
            print(f"🚀 Scan session started: {self.current_session_id}")
            
            # Resetear progreso
            self.interface.progress_var.set(0)
            self.interface.phase_text.set("Initializing Matrix scan...")
            
            # Configuración de escaneo
            scan_config = {
                'include_subdirs': self.interface.include_subdirs.get(),
                'show_hidden': self.interface.show_hidden.get(),
                'verify_checksums': self.interface.verify_checksums.get(),
                'detect_duplicates': self.interface.detect_duplicates.get(),
                'show_previews': self.interface.show_previews.get(),
                'animated_icons': self.interface.animated_icons.get(),
                'auto_save': self.interface.auto_save.get()
            }
            
            print(f"🔧 Scan config: {scan_config}")
            
            # Crear sesión en base de datos
            success = self.db_manager.create_session(
                self.current_session_id,
                dir_a,
                dir_b,
                scan_config
            )
            
            if not success:
                from tkinter import messagebox
                messagebox.showerror(
                    "Matrix Scanner Enterprise",
                    "Failed to create database session"
                )
                self.reset_scan_state()
                return
            
            print("✅ Database session created")
            
            # Actualizar estado
            self.interface.status_text.set("MATRIX SCAN INITIATED")
            
            # Limpiar resultados anteriores
            self.interface.results_summary.config(state='normal')
            self.interface.results_summary.delete('1.0', 'end')
            self.interface.results_summary.insert('1.0', "🔮 MATRIX SCAN INITIATED\n\nInitializing enterprise-grade comparison...\n")
            self.interface.results_summary.config(state='disabled')
            
            # Iniciar escaneo en thread separado
            self.scan_thread = threading.Thread(
                target=self.perform_complete_scan,
                args=(dir_a, dir_b, scan_config),
                daemon=True
            )
            self.scan_thread.start()
            
            print(f"🚀 Matrix scan thread started")
            
        except Exception as e:
            error_msg = f"Error starting scan: {str(e)}"
            print(f"🔴 {error_msg}")
            from tkinter import messagebox
            messagebox.showerror("Matrix Scanner Enterprise Error", error_msg)
            self.reset_scan_state()
    
    def perform_complete_scan(self, dir_a: str, dir_b: str, config: dict):
        """Realizar escaneo completo en thread separado"""
        try:
            start_time = time.time()
            print(f"🔍 Starting complete scan: {dir_a} vs {dir_b}")
            
            # Callback para actualizar progreso
            def update_progress(message: str, percent: float):
                self.interface.update_progress(message, percent)
                self.update_results_text(f"[{percent:.0f}%] {message}")
                print(f"📊 Progress: {percent:.0f}% - {message}")
            
            # Fase 1: Escanear directorio A (0-40%)
            update_progress("Scanning Directory A...", 5)
            files_a = self.file_scanner.scan_directory(
                dir_a, self.current_session_id,
                progress_callback=lambda msg, pct: update_progress(f"Dir A: {msg}", 5 + pct * 0.35)
            )
            
            if self.file_scanner.cancel_requested:
                self.handle_scan_cancelled()
                return
            
            print(f"✅ Directory A scanned: {len(files_a):,} files")
            
            # Guardar archivos A en base de datos
            if files_a:
                self.db_manager.save_files_batch(self.current_session_id, files_a, 'A')
                print(f"💾 Saved {len(files_a):,} files from directory A")
            
            # Fase 2: Escanear directorio B (40-80%)
            update_progress("Scanning Directory B...", 40)
            files_b = self.file_scanner.scan_directory(
                dir_b, self.current_session_id,
                progress_callback=lambda msg, pct: update_progress(f"Dir B: {msg}", 40 + pct * 0.35)
            )
            
            if self.file_scanner.cancel_requested:
                self.handle_scan_cancelled()
                return
            
            print(f"✅ Directory B scanned: {len(files_b):,} files")
            
            # Guardar archivos B en base de datos
            if files_b:
                self.db_manager.save_files_batch(self.current_session_id, files_b, 'B')
                print(f"💾 Saved {len(files_b):,} files from directory B")
            
            # Fase 3: Comparar directorios (80-100%)
            update_progress("Comparing directories...", 80)
            self.scan_results = self.comparator.compare_directories(
                self.current_session_id, files_a, files_b,
                progress_callback=lambda msg, pct: update_progress(f"Compare: {msg}", 80 + pct * 0.2)
            )
            
            if self.comparator.cancel_requested:
                self.handle_scan_cancelled()
                return
            
            # Finalizar escaneo
            elapsed = time.time() - start_time
            update_progress("Scan completed", 100)
            
            print(f"✅ Comparison completed in {elapsed:.2f}s")
            if self.scan_results:
                print(f"📊 Results: {len(self.scan_results.get('common_files', [])):,} common, {len(self.scan_results.get('different_files', [])):,} different")
            
            # Actualizar estadísticas en base de datos
            if self.scan_results:
                stats = {
                    'status': 'COMPLETED',
                    'total_a': len(files_a),
                    'total_b': len(files_b),
                    'common': len(self.scan_results['common_files']),
                    'different': len(self.scan_results['different_files']),
                    'duplicates': len(self.scan_results['image_duplicates']),
                    'performance': {
                        'elapsed_time': elapsed,
                        'files_per_second': (len(files_a) + len(files_b)) / elapsed if elapsed > 0 else 0,
                        'memory_peak_mb': self.file_scanner.stats.get('memory_peak', 0)
                    }
                }
                self.db_manager.update_session_stats(self.current_session_id, stats)
                print("💾 Statistics saved to database")
            
            # Finalizar en UI thread
            self.interface.update_queue.put(lambda: self.finalize_scan_success(elapsed))
            
        except Exception as e:
            error_msg = f"Critical error during scan: {str(e)}"
            print(f"🔴 {error_msg}")
            import traceback
            traceback.print_exc()
            self.interface.update_queue.put(lambda: self.handle_scan_error(error_msg))
    
    def update_results_text(self, message: str):
        """Actualizar texto de resultados thread-safe"""
        def update():
            try:
                self.interface.results_summary.config(state='normal')
                self.interface.results_summary.insert('end', f"{message}\n")
                self.interface.results_summary.see('end')
                self.interface.results_summary.config(state='disabled')
            except Exception as e:
                print(f"⚠️ Error updating results text: {e}")
        
        self.interface.update_queue.put(update)
    
    def finalize_scan_success(self, elapsed_time: float):
        """Finalizar escaneo exitoso"""
        self.scanning = False
        self.interface.set_scanning_state(False)
        
        # Actualizar estado
        self.interface.status_text.set(f"MATRIX SCAN COMPLETE - {elapsed_time:.1f}s")
        
        # Mostrar resultados
        if self.scan_results:
            self.interface.display_results(self.scan_results)
        
        # Mostrar mensaje de éxito
        from tkinter import messagebox
        messagebox.showinfo(
            "Matrix Scanner Enterprise", 
            f"Scan completed successfully!\n\n"
            f"⏱️ Time: {elapsed_time:.1f} seconds\n"
            f"📊 Session: {self.current_session_id}\n"
            f"💾 All data saved to database"
        )
        
        print(f"✅ Matrix scan completed successfully in {elapsed_time:.1f}s")
    
    def handle_scan_error(self, error_message: str):
        """Manejar error de escaneo"""
        self.scanning = False
        self.interface.set_scanning_state(False)
        
        # Actualizar estado
        self.interface.status_text.set("MATRIX SCAN ERROR")
        
        # Mostrar error en resultados
        self.update_results_text(f"🔴 ERROR: {error_message}")
        
        # Mostrar mensaje de error
        from tkinter import messagebox
        messagebox.showerror("Matrix Scanner Enterprise Error", error_message)
        
        print(f"🔴 Matrix scan failed: {error_message}")
    
    def handle_scan_cancelled(self):
        """Manejar escaneo cancelado"""
        def finalize_cancel():
            self.scanning = False
            self.interface.set_scanning_state(False)
            
            # Resetear progreso
            self.interface.progress_var.set(0)
            self.interface.phase_text.set("Scan cancelled")
            
            # Actualizar estado
            self.interface.status_text.set("MATRIX SCAN CANCELLED")
            
            self.update_results_text("❌ SCAN CANCELLED BY USER")
            
            print("⚠️ Matrix scan cancelled by user")
        
        self.interface.update_queue.put(finalize_cancel)
    
    def abort_scan(self):
        """Abortar escaneo en progreso"""
        if not self.scanning:
            return
        
        print("🛑 Abort scan requested")
        
        # Solicitar cancelación en todos los componentes
        self.file_scanner.cancel_scan()
        self.comparator.cancel_comparison()
        
        # Actualizar UI
        self.interface.phase_text.set("Aborting scan...")
        self.interface.status_text.set("MATRIX SCAN ABORT REQUESTED")
        
        self.update_results_text("🛑 ABORT REQUESTED - Stopping scan...")
    
    def export_results(self, format_type: str):
        """Exportar resultados"""
        if not self.scan_results or not self.current_session_id:
            from tkinter import messagebox
            messagebox.showwarning("Matrix Scanner Enterprise", "No scan results to export")
            return
        
        try:
            from exporters.result_exporter import MatrixResultExporter
            
            exporter = MatrixResultExporter(self.config)
            filepath = exporter.export_results(
                self.current_session_id, 
                self.scan_results, 
                format_type
            )
            
            if filepath:
                from tkinter import messagebox
                messagebox.showinfo(
                    "Export Complete", 
                    f"Results exported successfully!\n\nFile: {filepath}"
                )
                print(f"📄 Results exported to: {filepath}")
            else:
                from tkinter import messagebox
                messagebox.showerror("Export Error", "Failed to export results")
                
        except Exception as e:
            error_msg = f"Error exporting results: {str(e)}"
            print(f"🔴 {error_msg}")
            from tkinter import messagebox
            messagebox.showerror("Export Error", error_msg)
    
    def reset_scan_state(self):
        """Resetear estado de escaneo"""
        self.scanning = False
        self.interface.set_scanning_state(False)
        self.interface.progress_var.set(0)
        self.interface.phase_text.set("Ready to scan")
    
    def run(self):
        """Ejecutar aplicación Matrix Scanner Enterprise"""
        try:
            print("🚀 Launching Matrix Scanner Enterprise interface...")
            
            # Ejecutar interfaz principal
            self.interface.run()
            
        except KeyboardInterrupt:
            print("\n🔮 Matrix Scanner Enterprise interrupted by user")
        except Exception as e:
            print(f"🔴 Critical error running application: {e}")
            import traceback
            traceback.print_exc()
            raise
        finally:
            print("🔮 Matrix Scanner Enterprise session terminated")

def main():
    """Función principal"""
    print("🔮" + "="*78 + "🔮")
    print("🔮 MATRIX SCANNER ENTERPRISE - WORKING VERSION 🔮")
    print("🔮" + "="*78 + "🔮")
    print("💻 Developed by JoseL Enc. JoseTusabe")
    print("📧 dev@soloylibre.com")
    print("🌐 JoseTusabe.com | SoloYLibre.com")
    print("📍 Bronx, NY - Roots: San José de Ocoa, Dominican Republic")
    print("🔮" + "="*78 + "🔮")
    print("")
    print("🟢 MATRIX SCANNER ENTERPRISE READY FOR DEPLOYMENT")
    print("")
    
    try:
        # Crear y ejecutar aplicación
        app = MatrixScannerApp()
        app.run()
        
    except Exception as e:
        print(f"🔴 CRITICAL ERROR: {e}")
        import traceback
        traceback.print_exc()
        
        try:
            from tkinter import messagebox
            messagebox.showerror(
                "Matrix Scanner Enterprise - Critical Error", 
                f"Critical error initializing application:\n\n{str(e)}\n\nCheck console for details."
            )
        except:
            pass
            
    finally:
        print("\n🔮 MATRIX SCANNER ENTERPRISE SESSION TERMINATED")
        print("💻 Thank you for using Matrix Scanner Enterprise by JoseTusabe")
        print("📧 For support: dev@soloylibre.com")
        print("🔮" + "="*78 + "🔮")

if __name__ == "__main__":
    main()
