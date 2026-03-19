"""
Setup Script

TODO: Customize for your project
- Update name, version, author
- Add your dependencies
- Add development dependencies

Reference: https://setuptools.pypa.io/en/latest/userguide/
"""

from setuptools import setup, find_packages

setup(
    name="production_ml",  # TODO: Change to your project name
    version="0.1.0",
    description="Production ML Pipeline",  # TODO: Update description
    author="Your Name",  # TODO: Update author
    packages=find_packages(),
    install_requires=[
        # TODO: Add your dependencies
        # "torch>=2.0.0",
        # "mlflow>=2.5.0",
        # Add more...
    ],
    extras_require={
        "dev": [
            # TODO: Add development dependencies
            # "pytest>=7.4.0",
            # "black>=23.0.0",
        ]
    },
    python_requires=">=3.9",
)
