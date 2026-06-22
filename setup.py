from setuptools import setup, find_packages

setup(
    name="md-table-formatter",
    version="1.0.0",
    description="A CLI tool to format and align Markdown tables",
    author="miasus-agentic",
    py_modules=["md_table_formatter"],
    python_requires=">=3.7",
    entry_points={
        "console_scripts": [
            "md-table-format=md_table_formatter:main",
        ],
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Topic :: Text Processing :: Markup :: Markdown",
    ],
)
