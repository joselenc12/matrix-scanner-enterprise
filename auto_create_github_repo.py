#!/usr/bin/env python3
"""
🔮 Matrix Scanner Enterprise - Auto GitHub Repository Creator
Script para crear automáticamente el repositorio en GitHub
"""

import subprocess
import sys
import time
from pathlib import Path

def print_banner():
    print("🔮" + "="*70 + "🔮")
    print("🔮 MATRIX SCANNER ENTERPRISE - AUTO GITHUB CREATOR 🔮")
    print("🔮" + "="*70 + "🔮")
    print("💻 Developed by JoseL Enc. JoseTusabe")
    print("📧 dev@soloylibre.com")
    print("🌐 GitHub: @joselenc12")
    print("🔮" + "="*70 + "🔮")
    print("")

def check_gh_cli():
    """Verificar si GitHub CLI está instalado"""
    print("🔧 CHECKING GITHUB CLI:")
    print("="*30)
    
    try:
        result = subprocess.run(["gh", "--version"], 
                              capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ GitHub CLI is installed")
            print(f"   Version: {result.stdout.strip()}")
            return True
        else:
            print("❌ GitHub CLI not found")
            return False
            
    except FileNotFoundError:
        print("❌ GitHub CLI not installed")
        return False
    except Exception as e:
        print(f"❌ Error checking GitHub CLI: {e}")
        return False

def install_gh_cli():
    """Intentar instalar GitHub CLI"""
    print("\n📦 ATTEMPTING TO INSTALL GITHUB CLI:")
    print("="*50)
    
    try:
        # Intentar instalar con winget (Windows)
        print("🔧 Installing GitHub CLI with winget...")
        result = subprocess.run(["winget", "install", "--id", "GitHub.cli"], 
                              capture_output=True, text=True, timeout=300)
        
        if result.returncode == 0:
            print("✅ GitHub CLI installed successfully!")
            return True
        else:
            print("❌ Failed to install GitHub CLI with winget")
            return False
            
    except FileNotFoundError:
        print("❌ winget not available")
        return False
    except subprocess.TimeoutExpired:
        print("❌ Installation timed out")
        return False
    except Exception as e:
        print(f"❌ Installation failed: {e}")
        return False

def show_manual_instructions():
    """Mostrar instrucciones manuales"""
    print("\n📋 MANUAL REPOSITORY CREATION:")
    print("="*40)
    print("Please create the repository manually:")
    print("")
    print("1. 🌐 Go to: https://github.com/joselenc12")
    print("2. 📝 Click 'New repository' (green button)")
    print("3. ⚙️ Repository settings:")
    print("   • Repository name: matrix-scanner-enterprise")
    print("   • Description: 🔮 Professional Directory Comparator with Enterprise Features")
    print("   • Visibility: Public ✅")
    print("   • Initialize this repository with:")
    print("     ❌ Do NOT add a README file")
    print("     ❌ Do NOT add .gitignore")
    print("     ❌ Do NOT choose a license")
    print("4. 🚀 Click 'Create repository'")
    print("5. 📤 After creation, run: git push -u origin main")

def attempt_push():
    """Intentar hacer push al repositorio"""
    print("\n📤 ATTEMPTING TO PUSH TO GITHUB:")
    print("="*45)
    
    try:
        result = subprocess.run(["git", "push", "-u", "origin", "main"], 
                              capture_output=True, text=True, timeout=120)
        
        if result.returncode == 0:
            print("✅ Successfully pushed to GitHub!")
            print("🌐 Repository URL: https://github.com/joselenc12/matrix-scanner-enterprise")
            return True
        else:
            print("❌ Push failed:")
            print(f"   Error: {result.stderr.strip()}")
            
            if "repository not found" in result.stderr.lower():
                print("\n💡 Repository doesn't exist on GitHub yet")
                print("   Please create it manually first")
            
            return False
            
    except subprocess.TimeoutExpired:
        print("❌ Push timed out")
        return False
    except Exception as e:
        print(f"❌ Push failed: {e}")
        return False

def verify_repository():
    """Verificar que el repositorio existe"""
    print("\n🔍 VERIFYING REPOSITORY:")
    print("="*35)
    
    try:
        import requests
        repo_url = "https://api.github.com/repos/joselenc12/matrix-scanner-enterprise"
        
        print(f"🔍 Checking: {repo_url}")
        response = requests.get(repo_url, timeout=10)
        
        if response.status_code == 200:
            repo_data = response.json()
            print("✅ Repository is LIVE on GitHub!")
            print(f"   📁 Name: {repo_data.get('name')}")
            print(f"   📝 Description: {repo_data.get('description', 'No description')}")
            print(f"   🌐 URL: {repo_data.get('html_url')}")
            return True
        elif response.status_code == 404:
            print("❌ Repository not found on GitHub")
            return False
        else:
            print(f"⚠️ Unexpected response: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ Error verifying repository: {e}")
        return False

def main():
    """Función principal"""
    print_banner()
    
    print("🚀 AUTOMATIC GITHUB REPOSITORY CREATION")
    print("="*55)
    
    try:
        # Verificar si el repositorio ya existe
        if verify_repository():
            print("\n✅ Repository already exists!")
            print("🔧 Attempting to push local changes...")
            
            if attempt_push():
                print("\n🎉 SUCCESS! Repository is updated on GitHub!")
                print("🌐 https://github.com/joselenc12/matrix-scanner-enterprise")
            else:
                print("\n⚠️ Repository exists but push failed")
                print("   Please check authentication and try: git push -u origin main")
            return
        
        # Verificar GitHub CLI
        if not check_gh_cli():
            print("\n🔧 GitHub CLI not found. Attempting installation...")
            if install_gh_cli():
                print("✅ GitHub CLI installed! Please restart terminal and run:")
                print("   gh auth login")
                print("   Then run this script again")
            else:
                print("\n❌ Could not install GitHub CLI automatically")
                show_manual_instructions()
            return
        
        # Si llegamos aquí, GitHub CLI está disponible
        print("\n🔐 GitHub CLI is available!")
        print("⚠️ You need to authenticate first:")
        print("   Run: gh auth login")
        print("   Then run this script again")
        
        show_manual_instructions()
        
        print("\n💻 Developed by JoseL Enc. JoseTusabe")
        print("📧 dev@soloylibre.com")
        print("🔮" + "="*70 + "🔮")
        
    except KeyboardInterrupt:
        print("\n\n🔮 Operation cancelled by user")
    except Exception as e:
        print(f"\n❌ Critical error: {e}")

if __name__ == "__main__":
    main()
