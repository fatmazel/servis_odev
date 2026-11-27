from setuptools import setup

package_name = 'alan_py'

setup(
    name=package_name,
    version='0.0.1',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Fatma Zehra Dogan',
    maintainer_email='ad@ornek.com',
    description='RectangleArea servisi icin sunucu ve istemci dugumleri',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'area_server = alan_py.area_server:main',
            'area_client = alan_py.area_client:main',
        ],
    },
)
