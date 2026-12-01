from hashlib import shake_128


print("=" * 40)
print("비전AI 스마트 안전관제 시스템")
print("=" * 40)
print("시스템 시작 준비 완료")
print("연결된 카메라: 4대")
print("등록된 작업자: 12명")
# start_message.py
print("=" * 50)
print("비전AI 스마트 안전관제 시스템")
print("=" * 50)
print("-" * 30)
print(" - 시스템 버전: v1.0")
print(" - 시작 시각: 2026-04-30 09:00:00")
print(" - 연결된 카메라: 4대")
print(" - 등록 작업자: 12명")
print()
print("시스템 가동 중...")

# 1. CSV 형식
print("CAM01", "위험감지", "2026-04-30 09:15", sep=",")
# 2. 날짜·경로 형식
print(2026, 4, 30, sep="-")
print("logs", "2026", "events.csv", sep="/")
# 3. 점진적·탭 정렬
print("점검", end=""); print("...")
print("CAM01", "09:15", sep="\t")

# worker_info.py
worker_id = "W2026045"
worker_name = "김안전"
worker_age = 35
risk_score = 25
is_active = True
print(worker_id, worker_name, sep=" | ")
# 재할당
risk_score = 80
print("점수:", risk_score)

# four_types.py
worker_count = 12 # int
average_score = 72.5 # float
worker_name = "김안전" # str
is_helmet_on = True # bool
# 연산 차이 확인
print(worker_count + 1) # 13
print(worker_name + " 작업자") # 김안전 작업자

# input_to_number.py
age_text = input("나이: ")
print(age_text, type(age_text)) # str !
# str → int 변환 후 계산
age = int(age_text)
print(age + 5) # 5년 후
# 점수 2개 입력 후 평균
s1 = int(input("1차: "))
s2 = int(input("2차: "))
print(f"평균: {(s1+s2)/2}")

# score_processing.py
score = int(input("위험 점수 (0-100): "))
# 백분율·등급·텍스트
percent = float(score)
grade = score // 20
risk_text = "점수: " + str(score)
# 0-19→0급
# 두 작업자 점수 평균
s1 = int(input("작업자 1: "))
s2 = int(input("작업자 2: "))
print(f"평균: {(s1+s2)/2}, 최대: {max(s1,s2)}")

# debug_practice.py
age1=input("작업자 1 나이: ")
age2=input("작업자 2 나이: ")
print(f"DEBUG: age1={age1}, type={type(age1)}")

total = age1 + age2 #str+str!
print(f"DEBUG: total={total}")

#수정: int로 변환
age1 = int(input("작업자1: "))
age2 = int(input("작업자2: "))
print(f"평균: {(age1+age2)/2}")