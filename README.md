#PYTHON SCRIPTS
-----

## Contents
*die roll - simple die roll script

*rice krispies - simulation of cereal boxes and collecting a secret prize

*project euler solutions - [project euler] (https://www.projecteuler.net) is a website for mathematics enthusiasts, these are programmatic solutions to 11 of their problems.

* python tutorial - created before all the other scripts, should help users to learn python from scratch.

* sorting algorithms - various sorting algorithms implemented in python.

* excel refine - my brain child from college. A simple python script to automate performing specific edits on an excel file, using simple data flow algorithms. I wrote the code so that you do not have to. Contributions and user feedback are welcome! I strongly advise that you read your excel file before using this script. Data input is performed using the xlrd package found in the python package index, and data output is performed using the xlwt package also found in the python package index.

* turtles - playing with python turtle graphics


## Useful Notes
[Official Python Documentation] (https://www.python.org/doc/), here you will find useful resources for using python, including an introduction to OOP python.

[Python Package Index] (https://pypi.python.org/pypi), here you will find an array of packages to use with your projects. xlwt and xlrd packages can be downloaded from here.

[OS Module] (https://docs.python.org/2/library/os.path.html), follow this link to learn more about the OS module.

Some of the dependent modules have been provided in the directory *'/dependencies'*. However, I suggest that you follow the **python package index** above to find the documentation for the modules, and updated versions of the modules. The *'test files'* provided were randomly generated, please do not expect them to be accurate e.g. if Jane is listed as a male.  Generate your own *'test files'* or simply use the file you actually need to edit.


## Use Instructions
The script requires python2.X and has not been upgraded for use on later versions of python. These are linux/unix install instructions.

### Python 2.x (required for most scripts)

    sudo apt-get install python2.x

*Note:* that pip3 will require Python 3.4 and above.

### Python 3.5
    sudo apt-get update

    sudo apt-get install python3.5 python3.5-dev python3.5-doc python3.5-examples python3.5-venv

*Note:* python3.5 is required by some packages.

### Python Dependencies e.g PIP (required to install and run other packages)
    sudo apt-get install python3-pip python3-wheel python-pil

### Python Packages: XLRD, XWLT
    sudo pip3 install --upgrade pip

Confirm that the right version of pip has been installed, and it is attached or pointing to the python3.5 (or later) interpreter and not any other version of python, by running the following command:

    sudo pip3 -V 

This matters because some packages will not run on a older versions of pip.

    sudo pip3 install xlrd xlwt 

OR

    sudo python3.5 -m pip install xlrd xlwt 

Remember to check the project dependencies. Scripts with missing dependencies will break, so pay attention to the log message, and resolve it accordingly.

----

You may wish to use other python tools to perform some of the operations completed by my scripts. Feel free to do further research on python and download, install, and employ the necessary tools. You may find this more rewarding than doing things exactly as I have.
