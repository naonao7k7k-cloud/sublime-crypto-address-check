import re
import sublime
import sublime_plugin

RULES = {
    "eth": (re.compile(r"^0x[0-9a-fA-F]{40}$"), False),
    "btc": (re.compile(r"^(bc1|[13])[a-zA-HJ-NP-Z0-9]{25,62}$"), False),
    "sol": (re.compile(r"^[1-9A-HJ-NP-Za-km-z]{32,44}$"), False),
    "trx": (re.compile(r"^T[1-9A-HJ-NP-Za-km-z]{33}$"), False),
    "xrp": (re.compile(r"^r[1-9A-HJ-NP-Za-km-z]{24,34}$"), True),
    "xlm": (re.compile(r"^G[A-Z2-7]{55}$"), True),
    "ton": (re.compile(r"^(EQ|UQ)[A-Za-z0-9_-]{46}$"), True),
}


class CryptoAddressValidateCommand(sublime_plugin.TextCommand):
    def run(self, edit):
        for region in self.view.sel():
            text = self.view.substr(region).strip()
            if not text:
                continue
            matched = [net.upper() + (" (Memo/Tag Required)" if memo else "") for net, (rx, memo) in RULES.items() if rx.match(text)]
            if matched:
                sublime.status_message("Valid address format: " + ", ".join(matched))
            else:
                sublime.status_message("Unrecognized cryptocurrency address format")
