from setuptools import setup, find_packages
from pathlib import Path

# Read the contents of README file
this_directory = Path(__file__).parent
long_description = (this_directory / "README.md").read_text(encoding='utf-8')

setup(
    name="skebby-sdk",
    version="1.0.0",
    description="A comprehensive Python SDK for the Skebby SMS API",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="Valeriy Glavatskyy",
    author_email="valeriyglavatskyy@gmail.com",
    url="https://github.com/valeriyglavatskyy/skebby-sdk",
    project_urls={
        "Documentation": "https://github.com/valeriyglavatskyy/skebby-sdk#readme",
        "Source": "https://github.com/valeriyglavatskyy/skebby-sdk",
        "Issues": "https://github.com/valeriyglavatskyy/skebby-sdk/issues",
        "Skebby API Docs": "https://developers.skebby.it/",
    },
    packages=find_packages(exclude=["tests", "tests.*", "examples", "examples.*"]),
    install_requires=[
        "requests>=2.25.0",
    ],
    extras_require={
        "dev": [
            "pytest>=6.0",
            "pytest-cov>=2.10",
            "black>=21.0",
            "flake8>=3.8",
            "mypy>=0.900",
            "twine>=3.4",
            "build>=0.7",
        ],
    },
    python_requires=">=3.6",
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.6",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Communications",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Operating System :: OS Independent",
    ],
    keywords="skebby sms api sdk messaging two-factor 2fa",
    license="MIT",
)
