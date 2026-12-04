from math import pi

print(f'{pi:.2f}')       # 小数点以下2桁
print(f'{pi:.0%}')       # パーセント表示
print(f'{int(pi):->4}')  # -で埋めて右寄せ
print(f'{int(pi):0>4}')  # 0で埋めて右寄せ
print(f'{int(pi):-<4}')  # -で埋めて左寄せ