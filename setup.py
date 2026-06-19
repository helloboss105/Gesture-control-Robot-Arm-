from setuptools import find_packages, setup

package_name = 'gesture_arm_control'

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
    maintainer='hello-boss',
    maintainer_email='helloboss105@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
                'hand_tracker = gesture_arm_control.hand_tracker:main',
                'gesture_classifier = gesture_arm_control.gesture_classifier:main',
                'hand_pose = gesture_arm_control.hand_pose:main',

        ],
    },
)
