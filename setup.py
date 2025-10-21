"""
Setup script pour l'installation du package Tech Is Here Pomodoro.

Ce fichier permet d'installer le package en mode développement :
    pip install -e .

Ou de créer une distribution :
    python setup.py sdist bdist_wheel
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("src/version.py", "r", encoding="utf-8") as f:
    exec(f.read())

setup(
    name="tech_ishere_pomodoro",
    version=__version__,
    author="Tech Is Here — Sofiane SEKKAI",
    author_email="",
    description="Un timer Pomodoro simple et efficace créé avec Python et Tkinter",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="",
    packages=find_packages(include=["tech_ishere_pomodoro", "tech_ishere_pomodoro.*"]),
    package_dir={"": "."},
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: End Users/Desktop",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
    ],
    python_requires=">=3.10",
    entry_points={
        "console_scripts": [
            "pomodoro=tech_ishere_pomodoro.src.app:main",
        ],
    },
    include_package_data=True,
    package_data={
        "tech_ishere_pomodoro": ["icon.png"],
    },
    zip_safe=False,
)