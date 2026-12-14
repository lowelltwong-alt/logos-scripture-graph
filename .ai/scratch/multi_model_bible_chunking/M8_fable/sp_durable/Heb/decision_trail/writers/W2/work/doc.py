import ast,sys
T='C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Heb/tools/'
for f in sys.argv[2:]:
    s=open(T+f,encoding='utf-8').read(); print('#####',f); print((ast.get_docstring(ast.parse(s)) or '')[:int(sys.argv[1])])
