from setuptools import setup, find_packages

setup(
    name='RepoForge',
    version='0.1.0',
    packages=find_packages(),
    entry_points={
        'console_scripts': [
            'repoforge=repo_forge.cli:cli',
        ],
    },
)
