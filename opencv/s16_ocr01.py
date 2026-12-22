import cv2
import pytesseract

# 이진화
# img = cv2.imread("./images/hello_world2.jpg")
# dst = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# text = pytesseract.image_to_string(dst, lang="kor+eng")
# print(text)

# 이진화(1차) -> 번짐 부분이 심함
# img = cv2.imread("./images/hello_world.jpg")
# gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# _, binary = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

# text = pytesseract.image_to_string(binary, lang="kor+eng")
# print(text)

# 전처리(2차)
# img = cv2.imread("./images/hello_world.jpg")
# gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# # 확대
# gray = cv2.resize(gray, None, fx=3, fy=3, interpolation=cv2.INTER_CUBIC)

# # 노이즈 줄이기
# gray = cv2.medianBlur(gray, 5)

# _, binary = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY_INV)

# 전처리 (3차)
img = cv2.imread("./images/hello_world.jpg")
green = img[:, :, 1]

# 이진화
_, binary = cv2.threshold(green, 190, 255, cv2.THRESH_BINARY_INV)
text = pytesseract.image_to_string(binary, lang="kor+eng")
print(text)


cv2.imshow("binary", binary)
cv2.waitKey(0)
cv2.destroyAllWindows()
