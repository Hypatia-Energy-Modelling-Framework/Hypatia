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
    version="0.3.0",
    packages=find_packages(),
    license="Apache 2.0",
    python_requires=">=3.10",
    package_data={"": ["*.txt", "*.dat", "*.doc", "*.rst", "*.xlsx"]},
    install_requires=[
        "cvxpy >= 1.1.18",
        "pandas >= 1.3.3",
        "numpy >= 1.21.2",
        "xlsxwriter >= 1.3.7",
        "plotly >= 4.12.0",
        "nbformat >= 4.2.0",  # plotly needs it to show plots inside Jupyter
        "openpyxl >= 3.0.6",
        "IPython >= 7.22.0",
      #  "cvxopt >= 1.2.7",
    ],
    classifiers=[
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Intended Audience :: End Users/Desktop",
        "Intended Audience :: Developers",
        "Intended Audience :: Science/Research",
        "Operating System :: MacOS :: MacOS X",
        "Operating System :: Microsoft :: Windows",
        "Programming Language :: Python",
        "Topic :: Scientific/Engineering",
    ],
)
