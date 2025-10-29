import random

select = ["가위", "바위", "보"]
win = ["무승부!!", "승리!!", "패배!!"]


def check_winner(_user, _com):
    if _user == _com:
        return 0
    elif abs(_user - _com) == 1:
        v = 1 if _user > _com else 2
        return v
    elif abs(_user - _com) == 2:
        v = 2 if _user > _com else 1
        return v
    return 9


def get_input():
    while True:
        output = [f"{i}:{s}" for i, s in enumerate(select)]
        try:
            user = int(input(f"{' '.join(output)}\n숫자를 입력하세요.> "))
            if user >= 0 and user < len(select):
                return user
        except:
            pass
        print("잘못된 입력입니다. 다시 입력하세요.")


_com = random.randint(0, 2)
_user = get_input()
print("내 선택은 %s, 컴퓨터의 선택은 %s" % (select[_user], select[_com]))
r = check_winner(_user, _com)
print(f"\n=== {win[r]} ===\n")
