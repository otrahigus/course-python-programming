#Logical Error

nilai = 10
pembagi = 0
#hasil = nilai/pembagi

print(dir(locals()['__builtins__']))

try:
    nilai = 10
    pembagi = 0
    hasil=nilai/pembagi
except Exception as e:
    print("oops! ada error", e.__class__, '.')

'''
try:
    nilai= 10
    pembagi = 0
    hasil = nilai/pembagi

except Exception as e:
    print('Oops! Terjadi', e.__class__, '.')
'''