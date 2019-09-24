#PYTHON SCRIPTS
-----

## Contents
*die roll - simple die roll script

*rice krispies - simulation of cereal boxes and collecting a secret prize

*project euler solutions - [project euler] (https://www.projecteuler.net) is a website for mathematics enthusiasts, these are programmatic solutions to 11 of their problems.

* python tutorial - created before all the other scripts, should help users to learn python from scratch.

* sorting algorithms - various sorting algorithms implemented in python.

* excel refine - my brain child from college. A simple python script to automate performing specific edits on an excel file, using simple data flow algorithms. I wrote the code so that you do not have to. Contributions and user feedback are welcome! I strongly advise that you read your excel file before using this script.

* turtles - playing with python turtle graphics

* python machine learning - playing with python AI/machine learning tools. Algorithms in this file are taken directly from the machine learning tutorial found in the pdf in this repository. The original source of the document is [Digital Ocean] (http://assets.digitalocean.com/books/python/machine-learning-projects-python.pdf). If you have a vested interest in Machine Learning, continue and learn from experts at [Facebook](https://engineering.fb.com/ai-research/ai-revealed/).

There is a missing link for extra images outside of the mnist database to test our database on. After doing a bit of research online, I found the following [website](https://www.nist.gov/services-resources/software/public-domain-ocr) to be informative, and [this other one] (https://lionbridge.ai/datasets/15-best-ocr-handwriting-datasets/) to contain a broad sample. I also found a different [tutorial] (http://mxnet.incubator.apache.org/test/versions/0.10/tutorials/python/mnist.html) to help you on your journey of discovery.


## Useful Notes
[Data Input] This is carried out using the xlrd package found on the python package index.

[Data Output] This is carried out using the xlwt package found on the python package index.


[Official Python Documentation] (https://www.python.org/doc/), here you will find useful resources for using python, including an introduction to OOP python.

[Python Package Index] (https://pypi.python.org/pypi), here you will find an array of packages to use with your projects. xlwt and xlrd packages can be downloaded from here.

[OS Module] (https://docs.python.org/2/library/os.path.html), follow this link to learn more about the OS module.


Some of the dependent modules have been provided in the directory *'/dependencies'*. However, I suggest that you follow the **python package index** above to find the documentation for the modules, and updated versions of the modules. The *'test files'* provided were randomly generated, please do not expect them to be accurate e.g. if Jane is listed as a male.  Generate your own *'test files'* or simply use the file you actually need to edit.


## Use Instructions
The script requires python2.X and has not been upgraded for use on later versions of python. These are linux/unix install instructions.

### Python 2.x (required for most scripts)
<em>sudo apt-get install python2.x</em>

*Note:* that pip3 will require Python 3.4.

### Numpy, Scipy, Scikit-learn
<em>sudo apt-get install python-numpy python-scipy python-scikits-learn</em>

The above install can be substituted with the pip installation especially as that install could isolate your packages to an earlier version of python e.g. 2.X versus the one on which tensorflow will run.

### Pip (required to install packages)
<em>sudo apt-get install pip</em>

Remember our caveat from numpy, scipy, and scikit-learn - the substitution code is as follows:

<em>sudo pip install sklearn numpy scipy</em>

*Note:*  that tensorflow you will require pip3.

#### XLRD (required for excel refine)
<em>sudo pip install xlrd</em>

#### XWLT (required for excel refine)
<em>sudo pip install xlwt</em>

#### Tensorflow
<em>sudo pip install tensorflow</em>

---

You may wish to use other python tools to perform some of the operations completed by my scripts. Feel free to do further research on python and download, install, and employ the necessary tools. You may find this more rewarding than doing things exactly as I have.
