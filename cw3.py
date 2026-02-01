import cv2
import os

#Open CV grayscale

img=cv2.imread('C:/Users/shuvo/OneDrive/Documents/Aurin - Home/Python classes/practice/Open CV/images/dice.jpg', cv2.IMREAD_COLOR)
cv2.imshow('Dice', img)
cv2.waitKey(0)

img_grayscale=cv2.imread('C:/Users/shuvo/OneDrive/Documents/Aurin - Home/Python classes/practice/Open CV/images/dice.jpg', 0)
cv2.imshow('Dice Grayscale', img_grayscale)
cv2.waitKey(0)

img_grayscale_2=cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
cv2.imshow('Dice Grayscale 2', img_grayscale_2)
cv2.waitKey(0)

#Grayscale Image

rows,columns=img.shape[0:2]
for i in range(rows):
    for j in range(columns):
        img[i][j]=sum(img[i][j])*0.5
cv2.imshow('Dice Grayscale 3', img)
cv2.waitKey(0)

#Rotate Image

img=cv2.imread('C:/Users/shuvo/OneDrive/Documents/Aurin - Home/Python classes/practice/Open CV/images/dice.jpg', cv2.IMREAD_COLOR)
cv2.imshow('Dice', img)
cv2.waitKey(0)

rows,columns=img.shape[0:2]
rotation_metrics=cv2.getRotationMatrix2D((rows/2,columns/2),90,1)
img_rotated=cv2.warpAffine(img,rotation_metrics,(rows,columns))
cv2.imshow('Dice Rotated', img_rotated)
cv2.waitKey(0)

#Edge Detection

img_edge_detected=cv2.Canny(img,10,200)
cv2.imshow('Dice', img)
cv2.waitKey(0)

#HSV

img_hsv=cv2.cvtColor(img,cv2.COLOR_BGR2HSV)
cv2.imshow('Dice HSV', img_hsv)
cv2.waitKey(0)