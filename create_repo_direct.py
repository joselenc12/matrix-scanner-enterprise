#!/usr/bin/env python3
"""
🔮 Matrix Scanner Enterprise - Direct Repository Creator
Script para crear el repositorio directamente
"""

import subprocess
import sys
import webbrowser
from pathlib import Path

def print_banner():
    print("🔮" + "="*70 + "🔮")
    print("🔮 MATRIX SCANNER ENTERPRISE - DIRECT REPO CREATOR 🔮")
    print("🔮" + "="*70 + "🔮")
    print("💻 Developed by JoseL Enc. JoseTusabe")
    print("📧 dev@soloylibre.com")
    print("🌐 GitHub: @joselenc12")
    print("🔮" + "="*70 + "🔮")
    print("")

def open_github_new_repo():
    """Abrir página de creación de repositorio en GitHub"""
    print("🌐 OPENING GITHUB REPOSITORY CREATION PAGE:")
    print("="*55)
    
    try:
        url = "https://github.com/new"
        print(f"🔗 Opening: {url}")
        webbrowser.open(url)
        print("✅ GitHub repository creation page opened in browser")
        return True
    except Exception as e:
        print(f"❌ Error opening browser: {e}")
        return False

def show_detailed_instructions():
    """Mostrar instrucciones detalladas"""
    print("\n📋 REPOSITORY CREATION INSTRUCTIONS:")
    print("="*50)
    print("")
    print("The GitHub page should be open. Follow these steps:")
    print("")
    print("1. 📝 REPOSITORY NAME:")
    print("   Type: matrix-scanner-enterprise")
    print("")
    print("2. 📄 DESCRIPTION:")
    print("   🔮 Professional Directory Comparator with Enterprise Features")
    print("")
    print("3. ⚙️ SETTINGS:")
    print("   • ✅ Public")
    print("   • ❌ Do NOT add README")
    print("   • ❌ Do NOT add .gitignore")
    print("   • ❌ Do NOT add license")
    print("")
    print("4. 🚀 Click 'Create repository'")

def wait_for_creation():
    """Esperar que el usuario cree el repositorio"""
    print("\n⏳ WAITING FOR REPOSITORY CREATION:")
    print("="*45)
    input("Press Enter after creating the repository on GitHub...")
    return True

def verify_and_push():
    """Verificar repositorio y hacer push"""
    print("\n🔍 VERIFYING AND PUSHING:")
    print("="*35)
    
    try:
        import requests
        repo_url = "https://api.github.com/repos/joselenc12/matrix-scanner-enterprise"
        
        response = requests.get(repo_url, timeout=10)
        
        if response.status_code == 200:
            print("✅ Repository found!")
            
            # Hacer push
            result = subprocess.run(["git", "push", "-u", "origin", "main"], 
                                  capture_output=True, text=True, timeout=120)
            
            if result.returncode == 0:
                print("✅ Successfully pushed to GitHub!")
                print("🌐 https://github.com/joselenc12/matrix-scanner-enterprise")
                return True
            else:
                print("❌ Push failed:")
                print(f"   {result.stderr.strip()}")
                return False
        else:
            print("❌ Repository not found")
            return False
            
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def main():
    """Función principal"""
    print_banner()
    
    print("🚀 CREATING GITHUB REPOSITORY")
    print("="*40)
    
    try:
        if open_github_new_repo():
            show_detailed_instructions()
            
            if wait_for_creation():
                if verify_and_push():
                    print("\n🎉 SUCCESS! Repository is live!")
                    print("🌐 https://github.com/joselenc12/matrix-scanner-enterprise")
                else:
                    print("\n❌ Something went wrong")
        
        print("\n💻 Developed by JoseL Enc. JoseTusabe")
        print("🔮" + "="*70 + "🔮")
        
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()
