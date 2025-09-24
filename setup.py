from setuptools import setup, find_packages
setup(
    name="my-ai-helper",
    version="0.1.0",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    entry_points={"console_scripts": ["my-ai-helper=my-ai-helper.cli:main"]},
)
