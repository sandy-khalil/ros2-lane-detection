from setuptools import setup

package_name = 'lane_detection_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='sandy',
    description='Lane detection package',
    entry_points={
        'console_scripts': [
            'video_publisher = lane_detection_pkg.video_publisher:main',
            'lane_detection_node = lane_detection_pkg.lane_detection_node:main',
        ],
    },
)
