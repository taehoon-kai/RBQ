from setuptools import setup, find_packages

setup(name='rbq_sdk_py',
      version='1.0.1',
      author='Gurban',
      author_email='gurban@rainbow-robotics.com',
      long_description=open('README.md').read(),
      long_description_content_type="text/markdown",
      license="BSD-3-Clause",
      packages=find_packages(include=['rbq_sdk_py','rbq_sdk_py.*']),
      description='RBQ robot sdk for python',
      project_urls={
            "Source Code": "https://github.com/RainbowRobotics/RBQ/rbq_sdk_py",
      },
      python_requires='>=3.8',
      install_requires=[
            "cyclonedds==0.10.2",
            "numpy",
            "opencv-python",
      ],
      )
