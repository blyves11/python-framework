"""
Usage: pip install .[dev]
"""

import re
import sys

from setuptools import setup

# name of the package
PKGNAME = 'data_analysis'
# in case there is a collective super package, i.e. a mother namespace
# if not PKGNAME_QUALIFIED = PKGNAME
#PKGNAME_QUALIFIED = 'tools.' + PKGNAME


PKGNAME_QUALIFIED = PKGNAME
# minimal python version, will not install if someone tries to install with
# lower version
MIN_PYTHON_VERSION = (3, )

# what is needed for a user:  pip install -e .
install_require = ['numpy','matplotlib','scipy', 'pandas','PyWavelets']
# added pywt for wavelet denoising
# what is needed for a tester:  pip install -e .[test]
test_require = ['pytest', 'dill', 'tox']
# what is needed for a developer: pip install -e .[dev]
dev_require = test_require + [
    'pytest-cov', 'yapf==0.20', 'prospector', 'pre-commit', 'sphinx',
    'sphinx-rtd-theme', 'ipython'
]

# # we make it a habit to have a __version__="?.?.?" in the upmost __init__.py
# # file, and this lines extract the version from the __init__.py file
# with open('./{}/__init__.py'.format(PKGNAME_QUALIFIED.replace('.', '/')),
#           'r') as f:
#     MATCH_EXPR = "__version__[^'\]+['\"]([^'\"]+)"
#     print(re.search(MATCH_EXPR, f.read()))
#     VERSION = re.search(MATCH_EXPR, f.read()).group(1).strip()
#
# # throw error if version is too low
# if sys.version_info < MIN_PYTHON_VERSION:
#     raise ValueError(
#         'only Python {} and higher are supported'.format(
#             '.'.join(map(str, MIN_PYTHON_VERSION))
#         )
#     )

setup(
    name=PKGNAME_QUALIFIED,
    # version=VERSION,
    packages=[PKGNAME_QUALIFIED],
    # url='http://frescolinogroup.github.io/frescolino/pyhdf5io/' +
    # '.'.join(VERSION.split('.')[:2]),
    include_package_data=True,
    author='Yves Blickenstorfer',
    author_email='',
    # description=DESCRIPTION,
    install_requires=install_require,
    extras_require={
        'test': test_require,
        'dev': dev_require
    },
    # long_description=README,
    classifiers=[  # yapf: disable
        # 'License :: OSI Approved :: Apache Software License',
        'Programming Language :: Python :: 3',
        'Topic :: Utilities'
    ],
    # license='Apache',
)
