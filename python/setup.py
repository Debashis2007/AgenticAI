"""Setup configuration for Agentic AI Python package"""

from setuptools import setup, find_packages

setup(
    name="agentic-ai",
    version="1.0.0",
    description="Complete implementation of 10 agentic AI patterns in Python",
    author="GenAI Development",
    license="MIT",
    packages=find_packages(),
    python_requires=">=3.8",
    install_requires=[
        "httpx>=0.24.0",  # For async HTTP requests
        "pydantic>=1.10.0",  # For data validation
        "python-dotenv>=0.21.0",  # For environment variables
    ],
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "pytest-asyncio>=0.21.0",
            "pytest-cov>=4.0.0",
            "black>=23.0.0",
            "flake8>=6.0.0",
            "mypy>=1.0.0",
        ],
        "llm": [
            "openai>=0.27.0",  # For OpenAI API
            "anthropic>=0.3.0",  # For Anthropic API
        ],
    },
    entry_points={
        "console_scripts": [
            "agentic-ai=agentic_ai.cli:main",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
)
