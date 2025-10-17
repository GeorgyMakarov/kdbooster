from setuptools import setup, find_packages

setup(
  name='kdbooster',
  version='0.1.0',
  author='Georgii Makarov',
  author_email='',
  description='Kernel Density based transformation boosting feature separation',
  long_description=open('README.md').read(),
  long_description_content_type='text/markdown',
  url='https://github.com/GeorgyMakarov/kdbooster',
  packages=find_packages(),
  classifiers=[
    'Programming Language :: Python :: 3',
    'License :: OSI Approved :: GNU Affero General Public License v3 or later (AGPLv3+)',
    'Operating System :: OS Independent',
  ],
  python_requires='>=3.12',
  install_requires=[
    'numpy>=1.26.4',
    'pandas>=2.2.2',
    'umap>=0.5.9.post2',
    'scikit-learn>=1.6.1',
    'scipy>=1.13.1'
  ]
)