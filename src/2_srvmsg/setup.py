from setuptools import find_packages, setup

package_name = '2_srvmsg'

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
    maintainer='user03',
    maintainer_email='leegh623@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'service = 2_srvmsg.add_ints_client:main',
            'client = 2_srvmsg.add_ints_server:main',
            
            'test_server = 2_srvmsg.calc_LCM_GCD_server:main',
            'test_client = 2_srvmsg.calc_LCM_GCD_client:main',
        ],
    },
)
