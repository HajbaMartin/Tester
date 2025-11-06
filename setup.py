from setuptools import find_packages, setup
import os
from glob import glob

package_name = 'tester'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('tester/launch/*.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='hajb',
    maintainer_email='hajb@todo.todo',
    description='TODO: Package description',
    license='Apache-2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
        'scan_node = tester.scan_node:main',          
        'imu_node = tester.imu_node:main',
        ],
    },
)
