# [문제] 아래 코드를 수정하여 정상 작동시키세요.
import torch
import torchvision
import matplotlib.pyplot as plt # 버그 포인트 1

def start_exam():
    # 조건: 본인 정보 출력
    print("--------------------------------")
    print("Name: [여기에 이름 쓰기]") 
    print("Student ID: [여기에 학번 쓰기]")
    print("--------------------------------")

def main():
    start_exam()
    
    # 데이터를 불러오는 설정
    # 버그 포인트 2: 아래 줄 어딘가에 오타가 있거나 인자가 잘못됨
    dataset = torchvision.datasets.MNIST(root='./data', train=True, download=True, transform=torchvision.transforms.ToTensor())
    
    print("데이터 로드 완료!")
    
    # 버그 포인트 3: 파이썬의 핵심인 '이것'이 틀렸음
    if dataset:
         print(f"찾은 데이터 개수: {len(dataset)}개")

if __name__ == "__main__":
    main()