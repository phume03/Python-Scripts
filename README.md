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

* python machine learning - playing with python AI/machine learning tools. Algorithms in this file are taken directly from the machine learning tutorial found in the pdf in this repository, also found on [Digital Ocean] (http://assets.digitalocean.com/books/python/machine-learning-projects-python.pdf). If you have a vested interest in Machine Learning, continue and learn from experts at [Facebook](https://engineering.fb.com/ai-research/ai-revealed/) and [other independent scientists](http://alvinwan.com/).

There is a missing link for extra images outside of the mnist database to test our database on. After doing a bit of research online, I found the following [NIST](https://www.nist.gov/services-resources/software/public-domain-ocr) website to be informative, and this other one by [lionbridge] (https://lionbridge.ai/datasets/15-best-ocr-handwriting-datasets/) to contain a broad sample. I also found a different tutorial on [MXNET] (http://mxnet.incubator.apache.org/test/versions/0.10/tutorials/python/mnist.html) to help you on your journey of discovery.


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

### Python Packages: XLRD, XWLT, Numpy, Scipy, Scikit-learn
    sudo pip3 install --upgrade pip

Confirm that the right version of pip has been installed, and it is attached or pointing to the python3.5 (or later) interpreter and not any other version of python, by running the following command:

    sudo pip3 -V 

This matters because tensorflow, for example, will not run on any [version of pip lower than 19.0](https://www.tensorflow.org/install). If all is inorder then you may install the needed packages as follows:

    sudo pip3 install numpy scipy scikits-learn tensorflow tensorflow-cpu tensorflow-plot tensorflow-datasets xlrd xlwt gym opencv-python

OR

    sudo python3.5 -m pip install numpy scipy scikits-learn tensorflow tensorflow-cpu tensorflow-plot tensorflow-datasets xlrd xlwt gym opencv-python

Remember to check the project dependencies. Scripts with missing dependencies will break, so pay attention to the log message, and resolve it accordingly. For example, on testing the gym package library, I learned that some environments do  not come installed with the default gym package. So, I had to resolve them with the following code:

    sudo pip3 install gym[atari]


----

You may wish to use other python tools to perform some of the operations completed by my scripts. Feel free to do further research on python and download, install, and employ the necessary tools. You may find this more rewarding than doing things exactly as I have.
