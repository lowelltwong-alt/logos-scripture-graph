H='C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Heb/'
t=open(H+'Heb_web_clean.txt',encoding='utf-8',newline='').read()
a=t.index('===== HEBREWS 3'); b=t.index('===== HEBREWS 5')
print(t[a:b])
