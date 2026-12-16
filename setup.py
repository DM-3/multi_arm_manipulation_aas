import os
from glob import glob
from setuptools import find_packages, setup

package_name = 'multi_arm_manipulation_aas'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages', 
            ['resource/' + package_name]),
        ('share/' + package_name, 
            ['package.xml']),
        (os.path.join('share', package_name, 'launch'), 
            [f for f in glob('launch/*') if os.path.isfile(f)]),
        (os.path.join('share', package_name, 'config'),
            glob('config/*')),
        (os.path.join('share', package_name, 'helpers'),
            glob('helpers/*')),
        (os.path.join('share', package_name, 'srdf'),
            glob('srdf/*')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='mwerner',
    maintainer_email='m.werner.0@protonmail.com',
    description='TODO: Package description',
    license='Apache-2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
        ],
    },
)
