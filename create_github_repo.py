#!/usr/bin/env python3
"""
🔮 Matrix Scanner Enterprise - GitHub Repository Creator
Script para crear y verificar el repositorio de GitHub
"""

import subprocess
import sys
from pathlib import Path

def print_banner():
    print("🔮" + "="*70 + "🔮")
    print("🔮 MATRIX SCANNER ENTERPRISE - GITHUB REPO CREATOR 🔮")
    print("🔮" + "="*70 + "🔮")
    print("💻 Developed by JoseL Enc. JoseTusabe")
    print("📧 dev@soloylibre.com")
    print("🌐 GitHub: @joselenc12")
    print("🔮" + "="*70 + "🔮")
    print("")

def check_repository_exists():
    """Verificar si el repositorio existe en GitHub"""
    print("🔍 CHECKING IF REPOSITORY EXISTS ON GITHUB:")
    print("="*50)
    
    try:
        import requests
        repo_url = "https://api.github.com/repos/joselenc12/matrix-scanner-enterprise"
        response = requests.get(repo_url, timeout=10)
        
        if response.status_code == 200:
            print("✅ Repository exists on GitHub!")
            repo_data = response.json()
            print(f"   📁 Name: {repo_data.get('name')}")
            print(f"   📝 Description: {repo_data.get('description', 'No description')}")
            print(f"   🌐 URL: {repo_data.get('html_url')}")
            return True
        elif response.status_code == 404:
            print("❌ Repository does not exist on GitHub")
            return False
        else:
            print(f"⚠️ Unexpected response: {response.status_code}")
            return False
            
    except ImportError:
        print("⚠️ requests module not available, skipping online check")
        return False
    except Exception as e:
        print(f"❌ Error checking repository: {e}")
        return False

def show_manual_creation_steps():
    """Mostrar pasos para crear repositorio manualmente"""
    print("\n🔧 MANUAL REPOSITORY CREATION STEPS:")
    print("="*50)
    print("The repository doesn't exist yet. Follow these steps:")
    print("")
    print("1. 🌐 Go to GitHub:")
    print("   https://github.com/joselenc12")
    print("")
    print("2. 📝 Click 'New repository' (green button)")
    print("")
    print("3. ⚙️ Repository settings:")
    print("   • Repository name: matrix-scanner-enterprise")
    print("   • Description: 🔮 Professional Directory Comparator with Enterprise Features")
    print("   • Visibility: Public ✅")
    print("   • Initialize this repository with:")
    print("     ❌ Do NOT add a README file")
    print("     ❌ Do NOT add .gitignore")
    print("     ❌ Do NOT choose a license")
    print("")
    print("4. 🚀 Click 'Create repository'")
    print("")
    print("5. 📤 After creation, run:")
    print("   git push -u origin main")

def test_git_status():
    """Verificar estado de Git"""
    print("\n📋 CHECKING GIT STATUS:")
    print("="*30)
    
    try:
        # Verificar estado local
        result = subprocess.run(["git", "status", "--porcelain"], 
                              capture_output=True, text=True)
        
        if result.returncode != 0:
            print("❌ Not a git repository")
            return False
        
        if result.stdout.strip():
            print("⚠️ Uncommitted changes detected")
            return False
        
        print("✅ Local repository is clean")
        
        # Verificar remote
        result = subprocess.run(["git", "remote", "-v"], 
                              capture_output=True, text=True)
        
        if "joselenc12/matrix-scanner-enterprise" not in result.stdout:
            print("❌ Remote origin not configured correctly")
            return False
        
        print("✅ Remote origin configured correctly")
        
        # Mostrar commits
        result = subprocess.run(["git", "log", "--oneline", "-n", "2"], 
                              capture_output=True, text=True)
        if result.returncode == 0:
            print("✅ Recent commits:")
            for line in result.stdout.strip().split('\n')[:2]:
                print(f"   {line}")
        
        return True
            
    except Exception as e:
        print(f"❌ Git status check failed: {e}")
        return False

def attempt_push():
    """Intentar hacer push al repositorio"""
    print("\n🚀 ATTEMPTING TO PUSH TO GITHUB:")
    print("="*40)
    
    try:
        result = subprocess.run(["git", "push", "-u", "origin", "main"], 
                              capture_output=True, text=True, timeout=60)
        
        if result.returncode == 0:
            print("✅ Successfully pushed to GitHub!")
            print("🌐 Repository URL: https://github.com/joselenc12/matrix-scanner-enterprise")
            return True
        else:
            print("❌ Push failed:")
            print(f"   Error: {result.stderr}")
            
            if "repository not found" in result.stderr.lower():
                print("\n💡 The repository doesn't exist on GitHub yet.")
                print("   You need to create it manually first.")
            elif "authentication" in result.stderr.lower():
                print("\n💡 Authentication issue detected.")
                print("   Make sure you're logged in to GitHub.")
            
            return False
            
    except subprocess.TimeoutExpired:
        print("❌ Push timed out")
        return False
    except Exception as e:
        print(f"❌ Push failed: {e}")
        return False

def verify_files():
    """Verificar archivos necesarios"""
    print("\n📁 VERIFYING LOCAL FILES:")
    print("="*35)
    
    required_files = [
        "README.md", "LICENSE", "setup.py", "requirements.txt",
        ".gitignore", "CONTRIBUTING.md", "SECURITY.md"
    ]
    
    all_files_present = True
    for file_name in required_files:
        if Path(file_name).exists():
            print(f"✅ {file_name}")
        else:
            print(f"❌ {file_name} [MISSING]")
            all_files_present = False
    
    return all_files_present

def main():
    """Función principal"""
    print_banner()
    
    print("🔧 GITHUB REPOSITORY SETUP AND VERIFICATION")
    print("="*55)
    
    try:
        # Verificar archivos locales
        if not verify_files():
            print("\n❌ Some required files are missing!")
            return
        
        # Verificar Git
        if not test_git_status():
            print("\n❌ Git repository issues detected!")
            return
        
        # Verificar si el repositorio existe
        repo_exists = check_repository_exists()
        
        if not repo_exists:
            # Mostrar pasos para crear manualmente
            show_manual_creation_steps()
            
            print("\n⏳ NEXT STEPS:")
            print("="*20)
            print("1. Create the repository on GitHub using the steps above")
            print("2. Then run: git push -u origin main")
            print("3. Or run this script again after creating the repository")
            
        else:
            print("\n✅ Repository exists! Attempting to push...")
            attempt_push()
        
        print(f"\n📋 REPOSITORY INFORMATION:")
        print(f"   📁 Local Path: {Path.cwd()}")
        print(f"   🌐 GitHub URL: https://github.com/joselenc12/matrix-scanner-enterprise")
        print(f"   👨‍💻 Owner: joselenc12")
        print(f"   📦 Package: matrix-scanner-enterprise")
        
        print("\n💻 Developed by JoseL Enc. JoseTusabe")
        print("📧 dev@soloylibre.com")
        print("🔮" + "="*70 + "🔮")
        
    except KeyboardInterrupt:
        print("\n\n🔮 Operation cancelled by user")
    except Exception as e:
        print(f"\n❌ Critical error: {e}")

if __name__ == "__main__":
    main()
