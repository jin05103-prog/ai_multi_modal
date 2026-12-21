import cv2
import numpy as np

img = np.full((500, 500, 3), 255, np.uint8)

# 1. line: 직선
# cv2.line(이미지, (to), (from), (BGR), 굵기(thickness))
# cv2.line(img, (30,0), (300,300), (0, 255, 0), 2)

# 2. rectangel: 사각형
# cv2.rectangle((x, y, width, height), (BGR), 굵기(thickness))
cv2.rectangle(img, (200, 0), (100, 400), (255, 0 ,0), 3)
cv2.rectangle(img, (100, 0, 200, 200), (0, 255, 0), 1)

# 3. circle: 원형
# cv2.circle(이미지, (중심좌표), 반지름, 컬러, 굵기)
cv2.circle(img, (250, 250), 50, (0, 0, 255), -1)

# 4. putText: 텍스트
# cv2.putText(이미지, "문자열", (좌표), 폰트페이스, 폰트크기(enum), 라인타입)
cv2.putText(img, "Hello World", (300, 300), cv2.FONT_HERSHEY_PLAIN, 1, (0, 0, 0), 1, cv2.LINE_4)

cv2.imshow("img1", img)
cv2.waitKey()