jumin = input("주민등록번호 입력: ")


jumin = jumin.replace("-", "")


if len(jumin) != 13 or not jumin.isdigit():
    print("잘못된 주민등록번호")
else:
    code = jumin[6]

    
    if code in ['1', '3', '5', '7']:
        gender = "남자"
    elif code in ['2', '4', '6', '8']:
        gender = "여자"
    else:
        gender = "알 수 없음"

    
    if code in ['1', '2', '3', '4']:
        nationality = "내국인"
    elif code in ['5', '6', '7', '8']:
        nationality = "외국인"
    else:
        nationality = "알 수 없음"

    
    yy = jumin[0:2]
    mm = jumin[2:4]
    dd = jumin[4:6]

    if code in ['1', '2', '5', '6']:
        year = "19" + yy
    else:
        year = "20" + yy

    
    print("생년월일:", year, "년", mm, "월", dd, "일")
    print("성별:", gender)
    print("구분:", nationality)