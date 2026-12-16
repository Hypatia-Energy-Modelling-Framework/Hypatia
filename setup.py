# -*- coding: utf-8 -*-

from setuptools import find_packages, setup

setup(
    name="hypatia-py",
    description=(
        "An Operation and Planning Energy System Modelling Framework in Python"
    ),
    long_description=open("README.rst").read(),
    url="https://github.com/Hypatia-Energy-Modelling-Framework/Hypatia",
    author="Negar Namazifard",
    author_email="negarnamazifard@gmail.com",
    version="0.2.1",
    packages=find_packages(),
    license="Apache 2.0",
    python_requires="==3.8.20",
    package_data={"": ["*.txt", "*.dat", "*.doc", "*.rst", "*.xlsx"]},
    install_requires=[
        "pandas==2.0.3",
        "numpy==1.24.4",
        "xlsxwriter==1.3.7",
        "plotly==6.1.2",
        "openpyxl==3.1.5",
        "IPython==8.12.3",
        "cvxopt==1.3.2",
        "cvxpy==1.1.18",
        "SALib==1.4.8",
    ],
    classifiers=[
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Intended Audience :: End Users/Desktop",
        "Intended Audience :: Developers",
        "Intended Audience :: Science/Research",
        "Operating System :: MacOS :: MacOS X",
        "Operating System :: Microsoft :: Windows",
        "Programming Language :: Python",
        "Topic :: Scientific/Engineering",
    ],
)
