from setuptools import setup, find_packages

setup(
    name='maxheadroom-tech',
    version='1.0.0',
    description='Enterprise DLP Scanner for Code Security Analysis',
    author='MaxHeadroom Technologies',
    author_email='support@maxheadroom-tech.hefin.net',
    url='https://github.com/markmaxheadroom-tech/MaxHeadroom-Tech',
    packages=find_packages(),
    install_requires=[
        'pyyaml>=6.0',
        'requests>=2.28.0',
    ],
    python_requires='>=3.8',
    entry_points={
        'console_scripts': [
            'maxheadroom-scan=maxheadroom-tech.scanner:main',
        ],
    },
    classifiers=[
        'Development Status :: 4 - Beta',
        'Intended Audience :: Developers',
        'Topic :: Security',
        'Programming Language :: Python :: 3.8',
    ],
)