import hashlib,sys
SP=r'C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable'
EX=r'C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb\review\extracts'
items=[(SP+r'\Heb\review\Heb_rows.v2.jsonl','dcbf773589e6491b24de0b1814c64390c6484ba32c1277512eab19c2f1e496ba'),
(SP+r'\Heb\review\Heb_rows.v1.jsonl','d4022e5dbe1fb24764883a5b63ba37a2356222e17dd96d76e5cec20a24380cea'),
(SP+r'\Heb\review\changes_for_confirm.v1.json','6d8ccf75a5fa058fff43b6ae01ea050e2de8d3a9c72425a9eb5d4ec97c133054'),
(SP+r'\Heb\Heb_rp.txt','cb6f72f12f679352b26e883006f85c81b3716862abe7c79862642273e294e5de'),
(SP+r'\Heb\Heb_sbl.txt','ba30390e17c5cc6fabe15988fefcc51448dbaa5db1e4550ef666e4270edb9549'),
(SP+r'\Heb\Heb_web_clean.txt','17ab516dd5c533526ad698d0b4a188762bf53d027f13018dcb882ecceae29192'),
(SP+r'\Heb\pmarks_Heb.json','b1d6463b015c6891f4120e5faf591dd436259ff7ba72392816386fbea659cdd5'),
(SP+r'\Heb\heb_device_inventory.json','acd73b676f69ab2d9fa2ecb4f86fb33d75b63dc4dff4ef5fc7749f137d2bb8e4'),
(SP+r'\Heb\book_strategy_Heb.md','55e387f234b94b2e02aff8f2c9caf777b728fc8b19858959e03bc7b8135f09f3'),
(SP+r'\Heb\strategy_plan_Heb.json','a22a988aaa3cfbc3dd263003c12b862f86ee87a46bfc4a58009d05a95ae48197'),
(SP+r'\Heb\lexical\lexical_layer.py','ccbc3d5c8934bd92cc00d505f6653fc297009c2556464c30ff6260e225f0ca29'),
(SP+r'\Heb\lexical\MANIFEST.v1.json','45bd80b1f98d5b7ef93cba766a742e15130d4e55c81d89b53dba71a0990c370f'),
(SP+r'\Heb\lexical\heb_words.v1.jsonl','e19d7438a9133691b6f9c2955431900b968814b20315f4db05bf286e1d06dc36'),
(SP+r'\Heb\lexical\heb_lemmas.v1.jsonl','584806916ba810e834bdf0d722d7310acdeef0751d32c2f1b1a4e30c35bc741d'),
(EX+r'\rules_Heb.v1.json','83d052b142a092447eb915997bf4e4f840c3c4c63c52510c0f8e675c6e516b0e'),
(EX+r'\Heb_extract_P1.v1.jsonl','a365a1199858a2159460e684ee9a03d6d2011994f422248082a63ec1aa20f961'),
(EX+r'\Heb_extract_P2.v1.jsonl','58d295d37227f1db87f4b1cbb2d9a40f48fc1b279ca8eaedee59b69bc3d5888c'),
(EX+r'\Heb_extract_P3.v1.jsonl','ec1c6d942dff405ac1978586707a48249982bf5f9db918338661adb3bc163421'),
(EX+r'\Heb_extract_P4.v1.jsonl','6be817a2944518634e1245bf8c18d2b0ae7faa474fcf1e6c1d3705e7d4327b25'),
(EX+r'\Heb_extract_P5.v1.jsonl','6236a65c5a8c9bbc4a89ffdfa86a4455ad6ffe4f540808c5098bcf84cfadd76b'),
(EX+r'\Heb_extract_P6.v1.jsonl','93173a3e2cad9a754616f1f09d9d45cd585d3170d51d2563133dc08948a02b66'),
(EX+r'\Heb_extract_P7.v1.jsonl','a12b6a26a4b587b13a86f6a4782c627c0fed0f066d5c870dd5d1d91777923deb'),
(EX+r'\Heb_extract_P8.v1.jsonl','7cde6e2ed2c97f8c2e6bd4b5bee219ffc6c88b38c42de6c442d32520c7a37caf')]
bad=0
for p,h in items:
    d=hashlib.sha256(open(p,'rb').read()).hexdigest()
    if d!=h: bad+=1; print('MISMATCH',p,d)
print('checked',len(items),'bad',bad)
