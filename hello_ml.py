import pandas
import sklearn
import sys
import pandas as pd

def check_environment():
	print("Python Executable:", sys.executable)
	print("Python Version:", sys.version.split()[0])
	print("Scikit learn:", sklearn.__version__)
	print("Pandas:", pd.__version__)
	print("ML Environment is ready!")

if __name__=="__main__":
	check_environment()
