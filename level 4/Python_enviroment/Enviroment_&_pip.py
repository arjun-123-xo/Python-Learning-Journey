# pip=Pip Installs Packages.
# It is Python's package installer  
# It allows you to install external libraries and tools.
# Ex: 
''' Python doesn't include NumPy, Pandas or TensorFlow in its 
standard library. You can install them using pip.
'''
'''
Library	            Purpose
NumPy	     --->   Numerical calculations
Pandas	     --->   Data manipulation
Matplotlib   --->	Data visualization
Scikit-learn --->   Machine Learning
TensorFlow	 --->   Deep Learning
Flask	     --->   Backend development'''

# 1. pip install ___ : It help to install Packages of python

# 2. If we type pip list = It shows us installed Python packages.

# 3. pip show ___ : It Check a particular package

# 4. pip uninstall ___  :

# 5. Upgrade a package  : "python -m pip install --upgrade numpy"

# Important: python -m pip is often safer than directly using pip,
#           because it runs pip through the Python interpreter you selected.

'''
Virtual Environment का मतलब है हर project के लिए अलग Python environment बनाना,
ताकि एक project की libraries दूसरे project को affect न करें।
example : If project A : want NumPy 1.x
    and project B : Wants Numpy 2.x 

    so Not effect each other we use Virtual Environment
'''

# TO CREATE VIRTUAL ENVIRONMENT

''' 1. Create One folder: mkdir AI_Project
        cd AI_Project
'''
''' 2. Create a virtual environment:
        [python -m venv venv]
        
Explanation:
- python → Runs Python.
- -m → Runs a Python module.
- venv → Python's built-in virtual environment module.
- venv → Name of the environment folder.

'''

'''3. Activate the environment
        For Windows PowerShell:=  .\venv\Scripts\Activate.ps1
        For Windows CMD: venv\Scripts\activate.bat
'''


# After activation, you should see something like: [ (venv) PS C:\AI_Project> ]

# One Time Install Packages : python -m pip install numpy pandas matplotlib


# Deactivate the virtual environment : deactivate

# To work on the project again, activate it : .\venv\Scripts\Activate.ps1