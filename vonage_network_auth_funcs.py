"""مولّد تلقائياً — مكتبة vonage_network_auth لـ APL.

مكتبة vonage_network_auth للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية vonage_network_auth، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VONAGE_NETWORK_AUTH_FUNCS = {
    "فوناج_نيتورك_اوث_ريسبونسيس_توكين_ريسبونس": "vonage_network_auth.responses.TokenResponse",
    "فوناج_نيتورك_اوث_ريسبونسيس_ويدك_ريسبونس": "vonage_network_auth.responses.OidcResponse",
    "فوناج_نيتورك_اوث_ريكويستس_إنشاء_ويدك_ورل": "vonage_network_auth.requests.CreateOidcUrl",
    "فوناج_نيتورك_اوث_نيتورك_اوث_نيتورك_اوث": "vonage_network_auth.network_auth.NetworkAuth",
    "فوناج_نيتورك_اوث_نيتورك_اوث_نيتورك_اوث_جلب_رقم_فيريفيكاتيون_كامارا_توكين": "vonage_network_auth.network_auth.NetworkAuth.get_number_verification_camara_token",
    "فوناج_نيتورك_اوث_نيتورك_اوث_نيتورك_اوث_جلب_سيم_سواب_كامارا_توكين": "vonage_network_auth.network_auth.NetworkAuth.get_sim_swap_camara_token",
    "فوناج_نيتورك_اوث_نيتورك_اوث_نيتورك_اوث_جلب_ويدك_ورل": "vonage_network_auth.network_auth.NetworkAuth.get_oidc_url",
    "فوناج_نيتورك_اوث_نيتورك_اوث_نيتورك_اوث_ريكويست_سيم_سواب_اكسيس_توكين": "vonage_network_auth.network_auth.NetworkAuth.request_sim_swap_access_token",
    "فوناج_نيتورك_اوث_نيتورك_اوث_نيتورك_اوث_ماك_ويدك_اوث_يد_ريكويست": "vonage_network_auth.network_auth.NetworkAuth.make_oidc_auth_id_request",
}

VONAGE_NETWORK_AUTH_CONSTS = {
}

IMPORT_MODULES = ['vonage_network_auth', 'vonage_network_auth.network_auth', 'vonage_network_auth.requests', 'vonage_network_auth.responses']
IMPORT_CHECK = r"(?<![\w.])(?:vonage_network_auth)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VONAGE_NETWORK_AUTH_HELP = [
    "# vonage_network_auth - مكتبة vonage_network_auth للغة APL",
]

_VONAGE_NETWORK_AUTH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _vonage_network_auth_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VONAGE_NETWORK_AUTH_CONSTS:
        return VONAGE_NETWORK_AUTH_CONSTS[word]
    if word in VONAGE_NETWORK_AUTH_FUNCS:
        return VONAGE_NETWORK_AUTH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VONAGE_NETWORK_AUTH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VONAGE_NETWORK_AUTH_TOKEN.sub(_vonage_network_auth_replace, text)
