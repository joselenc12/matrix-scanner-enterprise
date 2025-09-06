#!/usr/bin/env python3
"""
🔮 Matrix Scanner Enterprise - Pre-Publication Check
Verificación final antes de publicar en GitHub
"""

import subprocess
import sys
from pathlib import Path

def print_banner():
    print("🔮" + "="*70 + "🔮")
    print("🔮 MATRIX SCANNER ENTERPRISE - PRE-PUBLICATION CHECK 🔮")
    print("🔮" + "="*70 + "🔮")
    print("💻 Developed by JoseL Enc. JoseTusabe")
    print("📧 dev@soloylibre.com")
    print("🌐 GitHub: @joselenc12")
    print("🔮" + "="*70 + "🔮")
    print("")

def check_git_status():
    print("📋 CHECKING GIT STATUS:")
    print("="*30)
    
    try:
        result = subprocess.run(["git", "status", "--porcelain"], 
                              capture_output=True, text=True)
        
        if result.returncode == 0:
            if result.stdout.strip():
                print("⚠️ Uncommitted changes found")
                return False
            else:
                print("✅ Working directory clean")
                
                result = subprocess.run(["git", "log", "--oneline", "-n", "1"], 
                                      capture_output=True, text=True)
                if result.returncode == 0:
                    print(f"✅ Latest commit: {result.stdout.strip()}")
                    
                    result = subprocess.run(["git", "remote", "-v"], 
                                          capture_output=True, text=True)
                    if result.returncode == 0 and "joselenc12/matrix-scanner-enterprise" in result.stdout:
                        print("✅ Remote origin configured correctly")
                        return True
                    else:
                        print("❌ Remote origin not configured correctly")
                        return False
                else:
                    print("❌ No commits found")
                    return False
        else:
            print("❌ Not a Git repository")
            return False
            
    except Exception as e:
        print(f"❌ Git check failed: {e}")
        return False

def check_github_files():
    print("\n📋 CHECKING GITHUB FILES:")
    print("="*35)
    
    github_files = {
        "README.md": "Main documentation",
        "LICENSE": "MIT License", 
        "CONTRIBUTING.md": "Contribution guidelines",
        "SECURITY.md": "Security policy",
        ".gitignore": "Git exclusions",
        "setup.py": "Package setup",
        "requirements.txt": "Dependencies"
    }
    
    all_present = True
    for file_path, description in github_files.items():
        if Path(file_path).exists():
            print(f"✅ {file_path} - {description}")
        else:
            print(f"❌ {file_path} - {description} [MISSING]")
            all_present = False
    
    return all_present

def check_readme_content():
    print("\n📋 CHECKING README CONTENT:")
    print("="*35)
    
    readme_path = Path("README.md")
    if not readme_path.exists():
        print("❌ README.md not found")
        return False
    
    content = readme_path.read_text(encoding='utf-8')
    
    required_sections = [
        "# 🔮 Matrix Scanner Enterprise",
        "[![Python]",
        "## 👨‍💻 Developer",
        "## 🚀 Quick Start",
        "## 💎 Enterprise Features"
    ]
    
    all_present = True
    for section in required_sections:
        if section in content:
            print(f"✅ {section}")
        else:
            print(f"❌ {section} [MISSING]")
            all_present = False
    
    if "joselenc12/matrix-scanner-enterprise" in content:
        print("✅ GitHub URLs updated correctly")
    else:
        print("❌ GitHub URLs not updated")
        all_present = False
    
    return all_present

def generate_summary():
    print("\n📊 PUBLICATION READINESS SUMMARY:")
    print("="*45)
    
    git_ok = check_git_status()
    files_ok = check_github_files()
    readme_ok = check_readme_content()
    
    checks = [git_ok, files_ok, readme_ok]
    passed = sum(checks)
    total = len(checks)
    score = (passed / total) * 100
    
    print(f"\n🎯 READINESS SCORE: {passed}/{total} ({score:.0f}%)")
    print(f"   📋 Git Status: {'✅ READY' if git_ok else '❌ ISSUES'}")
    print(f"   📁 GitHub Files: {'✅ READY' if files_ok else '❌ MISSING'}")
    print(f"   📖 README Content: {'✅ READY' if readme_ok else '❌ INCOMPLETE'}")
    
    if score >= 100:
        print(f"\n🟢 PERFECT! Ready for GitHub publication!")
        print(f"🚀 Execute: git push -u origin main")
    elif score >= 80:
        print(f"\n🟡 MOSTLY READY! Minor issues detected.")
    else:
        print(f"\n🔴 NOT READY! Major issues detected.")
    
    return score >= 80

def show_next_steps():
    print(f"\n🚀 NEXT STEPS FOR GITHUB PUBLICATION:")
    print(f"="*50)
    print(f"1. 🌐 Create repository on GitHub:")
    print(f"   - Go to https://github.com/joselenc12")
    print(f"   - Click 'New repository'")
    print(f"   - Name: matrix-scanner-enterprise")
    print(f"   - Description: Professional Directory Comparator with Enterprise Features")
    print(f"   - Public repository")
    print(f"   - Don't initialize with README/License")
    print(f"")
    print(f"2. 📤 Push to GitHub:")
    print(f"   git push -u origin main")
    print(f"")
    print(f"3. 🏷️ Create release v1.0.0")
    print(f"4. ⚙️ Configure repository settings")
    print(f"5. 📋 Add topics and description")

def main():
    print_banner()
    
    print("🔍 PRE-PUBLICATION VERIFICATION")
    print("="*40)
    
    try:
        ready = generate_summary()
        show_next_steps()
        
        print(f"\n📋 REPOSITORY INFORMATION:")
        print(f"   📁 Local Path: {Path.cwd()}")
        print(f"   🌐 Target URL: https://github.com/joselenc12/matrix-scanner-enterprise")
        print(f"   👨‍💻 Owner: joselenc12")
        print(f"   📦 Package: matrix-scanner-enterprise")
        print(f"   🏷️ Version: v1.0.0")
        
        if ready:
            print(f"\n🎉 MATRIX SCANNER ENTERPRISE IS READY FOR GITHUB!")
        else:
            print(f"\n⚠️ PLEASE FIX ISSUES BEFORE PUBLISHING")
        
        print("\n💻 Developed by JoseL Enc. JoseTusabe")
        print("📧 dev@soloylibre.com")
        print("🔮" + "="*70 + "🔮")
        
    except Exception as e:
        print(f"❌ Critical error during verification: {e}")

if __name__ == "__main__":
    main()
