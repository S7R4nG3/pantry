from setuptools import setup, find_packages

setup(
    name='pantry',
    version='0.1.0',
    description='A simple pantry inventory',
    author='Dave Streng',
    packages=find_packages(),
    install_requires=[
        'urllib3',
        'datetime',
        'fastapi',
        'uvicorn[standard]'
    ],
    python_requires='>=3.13'
)