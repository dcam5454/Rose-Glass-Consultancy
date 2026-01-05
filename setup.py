#!/usr/bin/env python3
"""
Rose Glass Consultancy - Setup Configuration
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="rose-glass-consultancy",
    version="1.0.0",
    author="Christopher MacGregor bin Joseph",
    author_email="chris@macgregorholding.com",
    description="Translation framework for business consulting and HNW concierge services",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/GreatPyreneseDad/rose-glass-consultancy",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Intended Audience :: Financial and Insurance Industry",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Office/Business",
    ],
    python_requires=">=3.10",
    install_requires=[
        "numpy>=1.24.0",
        "torch>=2.0.0",
    ],
    extras_require={
        "full": [
            "transformers>=4.30.0",
            "sentence-transformers>=2.2.0",
            "nltk>=3.8.0",
            "spacy>=3.6.0",
            "networkx>=3.1",
        ],
        "dev": [
            "pytest>=7.4.0",
            "black>=23.0.0",
            "mypy>=1.4.0",
        ],
        "api": [
            "fastapi>=0.100.0",
            "uvicorn>=0.23.0",
            "pydantic>=2.0.0",
        ],
    },
)
