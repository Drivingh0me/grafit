# grafit v0.1.5 (alpha)
A simple python script for fitting and plotting chemical kinetics data.
Some features also work well for other chemical data, such as plotting ESI_MS
data.

## How to install requirements with pip
Run the following in the grafit directory:
```
pip install -r requirements.txt
```

## How to run grafit
Run grafit by executing the grafit.py script with python3:
`python3 grafit.py <file path> <flags>`

The __file path__ argument is necessary.
If __a file path__ is not given, grafit will open up a gui to select a file.

### Flags
__-short/--long__ Desription, arg description. (number of arguments)
- __-b/--bounds__ Set bounds for fitting, eg. 0,0:100.3,1000. (1)
- __-d/--debug__ Sets debug mode to on.
__-e/--equation__ Sets function to fit, eg. "a * np.exp(-b * x)". (1)
- __-f/--fit__ Do not fit data to function.
- __-p/--plot__ Plots the data.
- __-E/--Excel__ Export to excel file.
- __-T/--Txt__ Export to text file.

### Flags that are not yet implemented
- __-a/--format__ Set the format for the data, eg. platereader.
- __-c/--control__ Chooses a script file to control grafit. (1)
