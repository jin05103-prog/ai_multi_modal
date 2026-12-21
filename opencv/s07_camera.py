import cv2
import sys
import os

# 0: 기본 카메라(웹캠) 장치 인덱스
# 1: 첫 번째로 인식된 카메라 장치
# 2: 두 번째로 인식된 카메라 장치

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("카메라를 열 수 없습니다.")
    sys.exit()

    # 카메라 정보 출력
print("카메라 불러오기 완료")
print(f"카메라 가로 사이즈: {int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))}")
print(f"카메라 세로 사이즈: {int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))}")
print(f"카메라 프레임 수: {int(cap.get(cv2.CAP_PROP_FRAME_COUNT))}")
print(f"FPS: {cap.get(cv2.CAP_PROP_FPS)}")

# 1. 카메라 불러오기
while True:
    ret, frame = cap.read()
    if not ret:
        break

    cv2.imshow("frame", frame)

    if cv2.waitKey(10) == 27:
        break

cap.release()
cv2.destroyAllWindows()

# 2. 카메라 사이즈 변경
# 3. 카메라 오픈
# 4. 카메라 종료