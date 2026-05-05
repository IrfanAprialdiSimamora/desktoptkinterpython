st=int(input("Masukkan Tinggi Segitiga="))
for i in range(st):
    for j in range(i + 1):
        print('* ' , end='')
    print('')
print("")
for i in range(st):
    for j in range(st):
        print('* ' , end='')
    st-=1
    print('')