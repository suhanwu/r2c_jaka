from setuptools import setup

package_name = 'camera_c170'

setup(
    name=package_name,
    version='0.1.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', [
            'launch/dual_c170.launch.py',
            'launch/camera_and_motor.launch.py',
        ]),
        ('share/' + package_name + '/config', [
            'config/camera0_params.yaml',
            'config/camera1_params.yaml',
            'config/camera0_calibration.yaml',
            'config/camera1_calibration.yaml',
        ]),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='dev',
    maintainer_email='dev@example.com',
    description='Launch package for two Logitech C170 USB cameras.',
    license='Apache License 2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [],
    },
)