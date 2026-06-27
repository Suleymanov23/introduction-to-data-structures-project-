# 1. Aşağıda verilmiş hər bir rəqəmin data tipini (type) tapın
a = 23
b = -0.7
c = 56.8

print(f'type of a is {type(a)}')
print(f'type of b is {type(b)}')
print(f'type of c is {type(c)}')

#%%
# 2. Aşağıda verilmiş kəsrli ədədi (float) əvvəl tam ədədə (int), sonra yenidən kəsrli ədədə (float) çevirin
d = 12.7

tam = int(d)
print(tam)

kesr = float(tam)
print(kesr)

#%%
# 4. Aşağıda verilmiş sətiri böyük hərflərə  və kiçik hərflərə  çevirin
ad = "Hessen"
boyuk = ad.upper()
kicik = ad.lower()
print(boyuk)
print(kicik)

#%%
# 5. Aşağıda verilmiş sətirin uzunluğunu ( hesablayın və 1-ci hərfini  indeks in tapin
salam = "Hello, World!"

print(len(salam))
print(salam.find('H'))

#%%
# 6. Aşağıda verilmiş iki sətiri (string) birləşdirin  və nəticəni çap edin
soz1 = "Python "
soz2 = "öyrənirik"

new_word = soz1 + soz2
print(new_word)

#%%
# 7. Aşağıda verilmiş sətirdə (string) "o" hərfini "a" ilə əvəz edin
cumle = "Hello World"

replaced_cumle = cumle.replace('o','a')
print(replaced_cumle)

#%%
# 8. Aşağıda verilmiş sətiri (string) boşluqlara görə parçalayın (bolun) və nəticəni siyahı (list) kimi saxlayın
cumle2 = "Bu bir testdir"

list_cumle = cumle2.split()
print(list_cumle)

#%%
# 9. Aşağıda verilmiş siyahıda (list) 2-ci elementi dəyişdirin və siyahını çap edin (print)
meyveler = ["alma", "banan", "gilas"]

meyveler[1] = 'soğan'
print(meyveler)

#%%
# 10. Aşağıda verilmiş siyahıya (list) yeni element əlavə edin  və siyahının uzunluğunu hesablayın
rengler = ["qırmızı", "yaşıl"]

rengler.append('yeni element')
print(rengler)

print(len(rengler))

#%%
# 11. Aşağıda verilmiş siyahıdan (list) 1-ci elementi silin və siyahını sıralayın
reqemler = [5, 3, 8, 1]

reqemler.pop(0)
reqemler.sort()
print(reqemler)

#%%
# 12. Aşağıda verilmiş iki siyahını (list) birləşdirin  və nəticəni çap edin
siyah1 = [1, 2]
siyah2 = [3, 4]

print(siyah1 + siyah2)

#ve ya:
siyah1.extend(siyah2)
print(siyah1)

#%%
# 13. Aşağıda verilmiş dictionary-e  "ad" açarının dəyərini dəyişdirin və çap edin
telebe = {"ad": "Ali", "yas": 20}

telebe['ad'] = 'Babak'
print(telebe)

#%%
# 14. Aşağıda verilmiş lüğətə (dictionary) yeni key -value cütlüyü əlavə edin və açarları çap edin
kitablar = {"Xəmsə": "Nizami Gəncəvi"}

kitablar['cinayet ve ceza']= 'Dostoyevski'
print(kitablar.keys())

#%%

# 15. Aşağıda verilmiş lüğətdən (dictionary) "yas" açarını silin  və nəticəni çap edin
insan = {"ad": "Vəli", "yas": 25}

del insan['yas']
print(insan)

#%%

# 16. Aşağıda verilmiş lüğətin (dictionary) dəyərlərini toplayın  və nəticəni çap edin
qiymetler = {"alma": 5, "banan": 3}

a = 0
for values in qiymetler.values():
  a += values
print(a)

#%%
# 17. Aşağıda verilmiş kortecdə (tuple) 2-ci elementi çıxarın və uzunluğunu hesablayın
kortec = ("qırmızı", "mavi", "yaşıl")

list_kortec = list(kortec)
list_kortec.pop(1)
print(tuple(list_kortec))
print(len(tuple(list_kortec)))

#%%
# 18. Aşağıda verilmiş sətiri (string) title metodu ilə dəyişdirin və çap edin (print)
basliq = "python dərsləri"

netice = basliq.title()
print(netice)

#%%
# 19. Aşağıda verilmiş lüğətdə (dictionary) get metodu ilə dəyər çıxarın və çap edin
get_info = {"şəhər": "Bakı"}

deyer = get_info.get('şəhər')
print(deyer)

#%%
# 20. Aşağıda verilmiş iki siyahını (list) zip ilə birləşdirin və çap edin (print)
zip1 = [1, 2]
zip2 = ["a", "b"]

cavab = list(zip(zip1,zip2))
print(cavab)

#%%
# 21. Aşağıda verilmiş sətiri (string) format metodu ilə doldurun və çap edin
format_cumle = "Mənim adım {} və yaşım {}"
adim = 'Babak'
yasim = 19

print('Mənim adım {} və yaşım {}'.format(adim,yasim))
#Bu da mumkundur: print(f'Mənim adım {adim} və yaşım {yasim}')