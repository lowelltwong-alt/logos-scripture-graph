# The two readers of the disputes record: their own files

`record_K1_out/` and `record_K2_out/` hold what the readers wrote: G = the grades, saved first; E = the entries and stories; L = the Greek words, the list and the page; `record_check_*.json` = all of it, joined by `review/assemble_record_check.py`, which copies the readers' words.
`record_K2_out/withdrawn.json` was made afterwards, by script, from that reader's own transcript: the seven findings it had written down and then took back.
`record_checks/` holds what was measured: what each reader was shown, and in what order it saved and opened its files.

Line ends: K1/E05.json: written by the reader with CR LF line ends, sha256 ebc17c4343e9e27c123ba7e876357cce9e04456425eec6cec2ced62cfc0d1291; kept here with LF, sha256 a87b46250072115c08a5c42dc2d6c863054a313c7676725f138608f9098cf8f0; K1/G05.json: written by the reader with CR LF line ends, sha256 5ccd15da90e6e8fbd420100956f58f3abfc21a6982848752e6c0c7715cbc1c1c; kept here with LF, sha256 0b47c95a242ec6225c935e00569edb127c374e1a5bf7de7fc9df3dc277ab1c26; K2/E09.json: written by the reader with CR LF line ends, sha256 1b3c72b639b9f776090f92b6415581c60be43f5d1f81cd8bbad06990e64e24aa; kept here with LF, sha256 315e24c0509c6cac5face8bacf5190f173296dc54fbcb3d4745ae86f8bfef9e5.
