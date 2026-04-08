score = {"민수":90, "지영":75, "철수":82}

top = max(score, key=score.get)  

print(top, score[top])