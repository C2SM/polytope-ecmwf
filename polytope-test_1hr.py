from polytope.api import Client
import datetime
from getpass import getpass

# --- Ask the credentials
# --- Ask the credentials
TOKEN = input('Please insert your token: ')

c = Client(
    address="https://api.svc.cscs.ch/cw/alpsb/v1",
    user_key=TOKEN,
)

target="/capstor/scratch/cscs/rlorenz/ecmwf-polytope/grib/era5.2t.202501010000.grib"

collection = "mars"
request = {
    "class": "ea",
    "type": "an",
    "stream": "oper",
    "expver": "0001",
    "repres": "sh",
    "levtype": "sfc",
    "param": "167",
    "date": "20250101",
    "time": "0000",
    "step": "00",
    "domain": "g",
    "target": target,
    "resol": "auto",
    "grid": "0.25/0.25",
}

r = c.retrieve(collection, request, target)


