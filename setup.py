from setuptools import setup, find_namespace_packages

with open("README.md", "r") as readme:
    long_desc = readme.read()

setup(
    name="valorantClientAPI",
    version="0.2.4",
    author="Jet612",
    description="Asynchronous Python wrapper for VALORANT's Client API ",
    long_description=long_desc,
    long_description_content_type="text/markdown",
    url="https://github.com/Jet612/VALORANT-Async-Client-API",
    project_urls={
        "Documentation": "https://github.com/Jet612/VALORANT-Async-Client-API/tree/main/docs",
        "Bug Tracker": "https://github.com/users/Jet612/projects/8",
    },
    classifiers=[
        "Programming Language :: Python :: 3.8",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Development Status :: 4 - Beta",
    ],
    package_dir={"": "src"},
    packages=find_namespace_packages(where="src"),
    include_package_data=True,
    python_requires=">=3.8",
    install_requires=[
                    'aiohttp==3.14.4',
                    'dataclass_wizard==0.22.2',
                    'requests==2.33.0',
                    'setuptools==84.1.0'
                    ]
)