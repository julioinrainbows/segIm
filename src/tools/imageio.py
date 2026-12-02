# This file contains the stream manipulation of the received and output images
import cv2 as cv
import p as plt
import numpy as np 

from pathlib import Path

def openImage(path : Path) -> np.array:
    img = cv.imread(path)
    img = cv.cvtColor(img, cv.COLOR_BGR2GRAY)

    if img is None:
        raise ValueError("Image not found.")
    return img


def writeImage(outputPath : Path, imwr: np.ndarray) -> None:
    if imwr is None:
        raise ValueError(f"Couldnt process the image to write.")

    outputPath.mkdir(parents=True, exist_ok=True)


    tf = cv.imwrite(outputPath,imwr)

    if not tf:
        raise ValueError(f"Couldnt write the image.")

