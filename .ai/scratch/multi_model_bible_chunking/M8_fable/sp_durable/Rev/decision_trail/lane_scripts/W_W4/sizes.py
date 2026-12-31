SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
for rel in [r"Rev\writer_lanes\_validate_writer_part_rev.py", r"Rev\tools\rev_lib.py", r"Rev\strategy_plan_Rev.json",
            r"Rev\pmarks_Rev.json", r"Rev\rev_device_inventory.json", r"Rev\rev_web_departures.v1.json",
            r"Rev\phase0_landed\SB\strategy_ruling_sb.json", r"Rev\phase0_landed\T1B\t1_ruling_t1b.json",
            r"Rev\phase0_landed\T3B\t3_ruling_t3b.json", r"Rev\phase0_landed\FXB\fx_ruling_fxb.json",
            r"Rev\tools\check_tiling.py", r"Rev\tools\run_validator_suite.py", r"Rev\tools\citation_sweep.py",
            r"Rev\tools\check_marks.py", r"Rev\tools\check_role_tokens.py", r"Rev\tools\ngram7.py",
            r"Rev\tools\check_web_quotes.py", r"Rev\tools\check_refs_mirror.py", r"Rev\tools\check_universals.py",
            r"Rev\tools\check_register.py", r"Rev\tools\cap_sweep.py", r"Rev\tools\check_placeholders.py",
            r"Rev\tools\normalize_greek_in_json.py", r"..\greek_substrate\tools\greek_lib.py"]:
    b = open(SP + "\\" + rel, "rb").read()
    print(rel, len(b), "bytes", b.count(b"\n"), "lines")
