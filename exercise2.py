import cv2

def detect_faces_webcam():
    # 얼굴 검출을 위한 가이드 데이터 로드 [cite: 45]
    cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    face_cascade = cv2.CascadeClassifier(cascade_path) 

    # 웹캠 열기 [cite: 49]
    cap = cv2.VideoCapture(0)

    while True:
        # 실시간 영상 프레임 읽기
        ret, frame = cap.read()
        if not ret:
            break

        # 처리 속도를 높이기 위해 흑백(Gray) 영상으로 변환
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # 영상에서 얼굴 위치 찾기
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)

        # 찾은 얼굴 위치에 파란색 사각형 그리기
        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)

        # 화면에 실시간 결과 출력
        cv2.imshow('Face Detection - Press q to quit', frame)

        # 'q' 키를 누르면 반복문 종료
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # 자원 해제 및 창 닫기
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    detect_faces_webcam()