# Copyright (c) 2026 Shoma Sato
# SPDX-License-Identifier: MIT

from setuptools import find_packages, setup

package_name = 'battery_alert'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Shoma Sato',
    maintainer_email='isigihhvnivs@gmail.com',
    description='バッテリーの残量に応じて警告を出すパッケージ',
    license='MIT',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'battery_monitor = battery_alert.battery_monitor:main',
        ],
    },
)
