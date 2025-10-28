import time


def countdown_timer(seconds):
    while seconds > 0:
        minutes, sec = divmod(seconds, 60)
        timer = f'{minutes:02}:{sec:02}'
        print(timer, end="\r")  # 현재 시간을 같은 줄에 출력
        time.sleep(1)  # 1초 대기
        seconds -= 1

    print("시간 종료!")


# 사용자로부터 카운트다운 시간(초)을 입력받습니다.
user_input = int(input("카운트다운 시간을 초 단위로 입력하세요: "))
countdown_timer(user_input)
