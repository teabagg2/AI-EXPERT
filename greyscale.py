import cv2
import os

current_dir = os.getcwd()
print(current_dir)

image = cv2.imread(current_dir + "/newimage.jpg")
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
resized_image = cv2.resize(gray_image, (224, 224))


cv2.imshow('loaded image', resized_image)

key = cv2.waitKey(0)
print ("Key pressed:", key)
if key == 115:
    cv2.imwrite('newimage.jpg', resized_image)
    print("image saved as newimage.jpg")
else:
    print("Image not saved.")
    
cv2.destroyAllWindows()

print("Image Loaded Successfully", resized_image.shape)
