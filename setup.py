"""
Matrix Scanner Enterprise - Setup Script
Desarrollado por JoseL Enc. JoseTusabe
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read README
readme_file = Path(__file__).parent / "README.md"
if readme_file.exists():
    with open(readme_file, "r", encoding="utf-8") as fh:
        long_description = fh.read()
else:
    long_description = "Professional Directory Comparator with Enterprise Features"

# Read requirements
requirements_file = Path(__file__).parent / "requirements.txt"
if requirements_file.exists():
    with open(requirements_file, "r", encoding="utf-8") as fh:
        requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]
else:
    requirements = ["Pillow>=10.0.0", "psutil>=5.9.0", "tqdm>=4.65.0"]

setup(
    name="matrix-scanner-enterprise",
    version="1.0.0",
    author="JoseL Enc. JoseTusabe",
    author_email="dev@soloylibre.com",
    description="Professional Directory Comparator with Enterprise Features",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/joselenc12/matrix-scanner-enterprise",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Developers",
        "Intended Audience :: System Administrators",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: System :: Filesystems",
        "Topic :: Utilities",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    extras_require={
        "dev": ["pytest>=7.0.0", "black>=23.0.0", "flake8>=6.0.0"],
        "video": ["opencv-python>=4.8.0"],
        "analysis": ["matplotlib>=3.7.0", "pandas>=2.0.0", "numpy>=1.24.0"],
    },
    entry_points={
        "console_scripts": [
            "matrix-scanner=matrix_scanner.main:main",
        ],
    },
    include_package_data=True,
    package_data={
        "matrix_scanner": ["config/*.json"],
    },
)
