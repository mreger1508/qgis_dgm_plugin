"""
Raster import functionality
"""

import logging
import rasterio
import numpy as np

from os import PathLike

# import exceptions
from ..exc.exceptions import BandCountError

def read_raster(rasterfilepath: PathLike):
    """
    Reads a rasterfile into numpy array.

    :param rasterfilepath: Path to rasterfile
    """
    # open rasterfile
    with rasterio.open(rasterfilepath) as src:
        raster = src.read() 

    # check if raster has only one band
    if len(raster) > 1:
        logging.error("Only single banded rasterfiles are supported!")
        raise BandCountError("Importer supports only rasterfiles with one single band.")

    print(len(raster))

read_raster("/Users/martinreger/Desktop/Python/qgis_dgm_plugin/downloads/dop_nrw_test.jp2")
