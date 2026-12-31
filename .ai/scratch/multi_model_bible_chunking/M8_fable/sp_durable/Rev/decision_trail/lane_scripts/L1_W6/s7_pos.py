import re, importlib.util
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
spec = importlib.util.spec_from_file_location("rev_lib", SP + r"\Rev\tools\rev_lib.py")
rl = importlib.util.module_from_spec(spec); spec.loader.exec_module(rl)
RP = {}
for line in open(SP + r"\Rev\Rev_rp.txt", encoding="utf-8"):
    r, t = line.rstrip("\n").split("\t", 1); m = re.match(r"Rev\.(\d+)\.(\d+)$", r); RP[(int(m[1]), int(m[2]))] = t
WEB = rl.load_web_clean()
def tail(t): return re.sub(r"[\s.,;\u00B7\u0387]+$", "", t)
ends = [((11, 19), "καὶ ἐγένοντο ἀστραπαὶ καὶ φωναὶ καὶ βρονταὶ καὶ χάλαζα μεγάλη"), ((12, 6), "ἡμέρας χιλίας διακοσίας ἑξήκοντα"),
        ((12, 12), "εἰδὼς ὅτι ὀλίγον καιρὸν ἔχει"), ((12, 17), "καὶ ἐχόντων τὴν μαρτυρίαν Ἰησοῦ"), ((13, 10), "Ὧδέ ἐστιν ἡ ὑπομονὴ καὶ ἡ πίστις τῶν ἁγίων"),
        ((13, 18), "ἑξακόσια ἑξήκοντα ἕξ"), ((13, 4), "Καὶ τίς δυνατὸς πολεμῆσαι μετ’ αὐτοῦ"), ((11, 14), "Ἡ οὐαὶ ἡ δευτέρα ἀπῆλθεν")]
for k, s in ends: print("ENDS", k, tail(RP[k]).endswith(s), "| tail:", tail(RP[k])[-45:])
opens = [((11, 15), "Καὶ ὁ ἕβδομος ἄγγελος ἐσάλπισεν"), ((12, 1), "Καὶ σημεῖον μέγα ὤφθη ἐν τῷ οὐρανῷ"), ((12, 7), "Καὶ ἐγένετο πόλεμος ἐν τῷ οὐρανῷ"),
         ((12, 13), "Καὶ ὅτε εἶδεν ὁ δράκων"), ((13, 1), "Καὶ ἐστάθην ἐπὶ τὴν ἄμμον τῆς θαλάσσης"), ((13, 5), "Καὶ ἐδόθη αὐτῷ στόμα λαλοῦν μεγάλα"),
         ((13, 11), "Καὶ εἶδον ἄλλο θηρίον ἀναβαῖνον ἐκ τῆς γῆς"), ((13, 18), "Ὧδε ἡ σοφία ἐστίν"), ((14, 1), "Καὶ εἶδον, καὶ ἰδού, τὸ ἀρνίον"), ((13, 9), "Εἴ τις ἔχει οὖς, ἀκουσάτω"), ((12, 10), "Καὶ ἤκουσα φωνὴν μεγάλην ἐν τῷ οὐρανῷ, λέγουσαν")]
for k, s in opens: print("OPENS", k, RP[k].startswith(s))
print("RP 11:14 has ἀπῆλθεν at:", RP[(11, 14)].find("ἀπῆλθεν"), "len", len(RP[(11, 14)]))
print("WEB 13:14:", WEB[(13, 14)][:160])
print("WEB 13:1:", WEB[(13, 1)][:120])
for k in [(12, 14), (12, 15)]: print("ὄφ in RP", k, [w for w in RP[k].split() if w.startswith("ὄφ")])
