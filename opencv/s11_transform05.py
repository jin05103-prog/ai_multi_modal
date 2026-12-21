import cv2
import numpy as np

srcQuad = [[196, 147], [381, 181], [324, 351], [119, 311]]

# 비스듬한 카드를 정면으로 세우기

img = cv2.imread("./images/card_m.jpg")
if img is None:
    raise FileNotFoundError("파일을 찾을 수 없습니다.")

w, h = 400, 500
srcQuad = np.array([[196, 147], [381, 181], [324, 351], [119, 311]], dtype=np.float32)

dstQuead = np.array([[0, 0], [w, 0], [w, h], [0, h]], dtype=np.float32)

pers = cv2.getPerspectiveTransform(srcQuad, dstQuead)
dst = cv2.warpPerspective(img, pers, (w, h))
cv2.imshow("img", img)
cv2.imshow("dst", dst)
cv2.waitKey(0)
cv2.destroyAllWindows()
