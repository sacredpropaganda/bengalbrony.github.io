from setuptools import find_packages, setup

setup(
    name='test_py_lib',
    packages=find_packages(include=['test_py_lib']),
    version='0.1.0',
    description='My first Python library',
    author='Ameera',
    license='MIT',
    install_requires=[],
    setup_requires=['pytest-runner'],
    tests_require=['pytest==9.0.3', 'np'],
    test_suite='tests',
)
