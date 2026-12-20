import cv2
import os

current_dir = os.getcwd()
print(current_dir)

image = cv2.imread(current_dir + "/example.jpg")

cv2.namedWindow('loaded image', cv2.WINDOW_NORMAL)
cv2.resizeWindow('loaded image', 500, 500)
cv2.imshow('loaded image', image)
key = cv2.waitKey(0)
cv2.destroyAllWindows()

print("Image Loaded Successfully", image.shape)
