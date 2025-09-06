#!/usr/bin/env python3
"""
🔮 Matrix Scanner Enterprise - GitHub Success Verifier
Script para verificar que la publicación en GitHub fue exitosa
"""

import subprocess
import sys
from pathlib import Path

def print_banner():
    print("🔮" + "="*70 + "🔮")
    print("🔮 MATRIX SCANNER ENTERPRISE - GITHUB SUCCESS VERIFIER 🔮")
    print("🔮" + "="*70 + "🔮")
    print("💻 Developed by JoseL Enc. JoseTusabe")
    print("📧 dev@soloylibre.com")
    print("🌐 GitHub: @joselenc12")
    print("🔮" + "="*70 + "🔮")
    print("")

def check_repository_online():
    """Verificar repositorio en línea"""
    print("🌐 CHECKING REPOSITORY ONLINE:")
    print("="*40)
    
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
            print(f"   👁️ Visibility: {'Public' if not repo_data.get('private') else 'Private'}")
            print(f"   ⭐ Stars: {repo_data.get('stargazers_count', 0)}")
            print(f"   🍴 Forks: {repo_data.get('forks_count', 0)}")
            return True
        elif response.status_code == 404:
            print("❌ Repository NOT FOUND on GitHub")
            print("   The repository hasn't been created yet")
            return False
        else:
            print(f"⚠️ Unexpected response: {response.status_code}")
            return False
            
    except ImportError:
        print("⚠️ requests module not available")
        print("   Cannot verify online, checking manually...")
        return None
    except Exception as e:
        print(f"❌ Error checking repository: {e}")
        return False

def check_local_git_status():
    """Verificar estado local de Git"""
    print("\n📋 CHECKING LOCAL GIT STATUS:")
    print("="*40)
    
    try:
        result = subprocess.run(["git", "status", "--porcelain"], 
                              capture_output=True, text=True)
        
        if result.returncode != 0:
            print("❌ Not a git repository")
            return False
        
        if result.stdout.strip():
            print("⚠️ Uncommitted changes detected")
            return False
        
        print("✅ Working directory is clean")
        
        result = subprocess.run(["git", "log", "--oneline", "-n", "1"], 
                              capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ Latest commit: {result.stdout.strip()}")
        
        return True
        
    except Exception as e:
        print(f"❌ Git status check failed: {e}")
        return False

def main():
    """Función principal"""
    print_banner()
    
    print("🔍 VERIFYING GITHUB PUBLICATION STATUS")
    print("="*50)
    
    try:
        local_ok = check_local_git_status()
        online_status = check_repository_online()
        
        if online_status is True and local_ok:
            print("\n🎉 SUCCESS! Repository is live on GitHub!")
            print("🌐 https://github.com/joselenc12/matrix-scanner-enterprise")
        elif online_status is False:
            print("\n❌ Repository not found on GitHub")
            print("🔧 Need to create repository manually")
        else:
            print("\n⚠️ Unable to verify online status")
        
        print(f"\n📋 STATUS SUMMARY:")
        print(f"   📁 Local Git: {'✅ OK' if local_ok else '❌ Issues'}")
        print(f"   🌐 GitHub: {'✅ LIVE' if online_status is True else '❌ NOT FOUND' if online_status is False else '⚠️ UNKNOWN'}")
        
        print("\n💻 Developed by JoseL Enc. JoseTusabe")
        print("📧 dev@soloylibre.com")
        print("🔮" + "="*70 + "🔮")
        
    except Exception as e:
        print(f"\n❌ Critical error: {e}")

if __name__ == "__main__":
    main()
