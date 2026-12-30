from setuptools import setup, find_packages

setup(
    name="text-summarizer",
    version="0.0.1",
    author="Ahmed",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
)