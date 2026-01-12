import cv2
image = cv2.imread('example.jpg')
gray_image= cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
resized_image = cv2.resize(gray_image, (800, 600))
cv2.imshow('Gray Image', resized_image)
key=cv2.waitKey(0)
if key== ord('s'):
    cv2.imwrite('gray_example.jpg', resized_image)
    print("Image saved as gray_example.jpg")
else:
    print("Image not saved.")
cv2.destroyAllWindows()
print("Gray image dimensions:", resized_image.shape)