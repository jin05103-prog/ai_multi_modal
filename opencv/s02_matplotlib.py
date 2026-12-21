import cv2
import matplotlib.pyplot as plt

img_gray = cv2.imread("./images/car_m.jpg", cv2.IMREAD_GRAYSCALE)
# IMREAD_COLOR: BGR
img_color_bgr = cv2.imread("./images/cat_m.jpg", cv2.IMREAD_COLOR)

# IMREAD_COLOR: RGB
img_color_rgb = cv2.cvtColor(img_color_bgr, cv2.COLOR_BGR2RGB)
# img_color_rgb = cv2.imread("./images/cat_m.jpg", cv2.IMREAD_COLOR_RGB)

plt.subplot(131)
plt.axis("off")
plt.imshow(img_gray, cmap="gray")

plt.subplot(132)
plt.axis("off")
plt.imshow(img_color_bgr)

plt.subplot(133)
plt.axis("off")
plt.imshow(img_color_rgb)

plt.show()

# cv2.imshow("img1", img_gray)
# cv2.imshow("img2", img_color_bgr)
# cv2.imshow("img3", img_color_rgb)

# cv2.waitKey()
