from setuptools import find_packages, setup
from os import path

top_level_directory = path.abspath(path.dirname(__file__))
with open(path.join(top_level_directory, "README.md"), encoding="utf-8") as file:
    long_description = file.read()

setup(
    name="nautobot_ui_plugin",
    version="2.0.0",
    url="https://github.com/francis-daigneault/nautobot-ui-plugin",
    description="A topology visualization plugin for Nautobot 3.x powered by the NeXt UI Toolkit.",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="Gesellschaft fuer wissenschaftliche Datenverarbeitung mbH Goettingen",
    author_email="netzadmin@gwdg.de",
    install_requires=["nautobot>=3.0.0,<4.0.0"],
    python_requires=">=3.10",
    packages=find_packages(),
    license="MIT",
    include_package_data=True,
    zip_safe=False,
    keywords=["nautobot", "nautobot-plugin", "nautobot-app", "plugin", "topology"],
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
        "License :: OSI Approved :: MIT License",
    ],
)
