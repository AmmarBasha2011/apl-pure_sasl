"""مولّد تلقائياً — مكتبة pure_sasl لـ APL.

مكتبة puresasl للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية puresasl، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PURE_SASL_FUNCS = {
    "بوريساسل_QOP": "puresasl.QOP",
    "بوريساسل_QOP_علم_فروم_اسم": "puresasl.QOP.flag_from_name",
    "بوريساسل_QOP_ناميس_فروم_بيتماسك": "puresasl.QOP.names_from_bitmask",
    "بوريساسل_SASL_بروتوكول_استثناء": "puresasl.SASLProtocolException",
    "بوريساسل_SASL_خطأ": "puresasl.SASLError",
    "بوريساسل_SASL_وارنينج": "puresasl.SASLWarning",
    "بوريساسل_كلينت_SASL_كلينت": "puresasl.client.SASLClient",
    "بوريساسل_كلينت_SASL_كلينت_بروسيس": "puresasl.client.SASLClient.process",
    "بوريساسل_كلينت_SASL_كلينت_تشوس_ميتشانيسم": "puresasl.client.SASLClient.choose_mechanism",
    "بوريساسل_كلينت_SASL_كلينت_ديسبوس": "puresasl.client.SASLClient.dispose",
    "بوريساسل_كلينت_SASL_كلينت_وراب": "puresasl.client.SASLClient.wrap",
    "بوريساسل_كلينت_SASL_كلينت_ونوراب": "puresasl.client.SASLClient.unwrap",
    "بوريساسل_ميتشانيسمس_إلى_بايتات": "puresasl.mechanisms.to_bytes",
    "بوريساسل_ميتشانيسمس_انونيماوس_ميتشانيسم": "puresasl.mechanisms.AnonymousMechanism",
    "بوريساسل_ميتشانيسمس_انونيماوس_ميتشانيسم_بروسيس": "puresasl.mechanisms.AnonymousMechanism.process",
    "بوريساسل_ميتشانيسمس_بلين_ميتشانيسم": "puresasl.mechanisms.PlainMechanism",
    "بوريساسل_ميتشانيسمس_بلين_ميتشانيسم_بروسيس": "puresasl.mechanisms.PlainMechanism.process",
    "بوريساسل_ميتشانيسمس_بلين_ميتشانيسم_ديسبوس": "puresasl.mechanisms.PlainMechanism.dispose",
    "بوريساسل_ميتشانيسمس_بلين_ميتشانيسم_وراب": "puresasl.mechanisms.PlainMechanism.wrap",
    "بوريساسل_ميتشانيسمس_بلين_ميتشانيسم_ونوراب": "puresasl.mechanisms.PlainMechanism.unwrap",
    "بوريساسل_ميتشانيسمس_جسابي_ميتشانيسم": "puresasl.mechanisms.GSSAPIMechanism",
    "بوريساسل_ميتشانيسمس_جسابي_ميتشانيسم_بروسيس": "puresasl.mechanisms.GSSAPIMechanism.process",
    "بوريساسل_ميتشانيسمس_جسابي_ميتشانيسم_ديسبوس": "puresasl.mechanisms.GSSAPIMechanism.dispose",
    "بوريساسل_ميتشانيسمس_جسابي_ميتشانيسم_وراب": "puresasl.mechanisms.GSSAPIMechanism.wrap",
    "بوريساسل_ميتشانيسمس_جسابي_ميتشانيسم_ونوراب": "puresasl.mechanisms.GSSAPIMechanism.unwrap",
    "بوريساسل_ميتشانيسمس_ديجيست_MD_5_ميتشانيسم": "puresasl.mechanisms.DigestMD5Mechanism",
    "بوريساسل_ميتشانيسمس_ديجيست_MD_5_ميتشانيسم_اوثينتيكات_سيرفير": "puresasl.mechanisms.DigestMD5Mechanism.authenticate_server",
    "بوريساسل_ميتشانيسمس_ديجيست_MD_5_ميتشانيسم_بارس_تشالينج": "puresasl.mechanisms.DigestMD5Mechanism.parse_challenge",
    "بوريساسل_ميتشانيسمس_ديجيست_MD_5_ميتشانيسم_بروسيس": "puresasl.mechanisms.DigestMD5Mechanism.process",
    "بوريساسل_ميتشانيسمس_ديجيست_MD_5_ميتشانيسم_جين_هاش": "puresasl.mechanisms.DigestMD5Mechanism.gen_hash",
    "بوريساسل_ميتشانيسمس_ديجيست_MD_5_ميتشانيسم_ديسبوس": "puresasl.mechanisms.DigestMD5Mechanism.dispose",
    "بوريساسل_ميتشانيسمس_ديجيست_MD_5_ميتشانيسم_ريسبونس": "puresasl.mechanisms.DigestMD5Mechanism.response",
    "بوريساسل_ميتشانيسمس_ديجيست_MD_5_ميتشانيسم_وراب": "puresasl.mechanisms.DigestMD5Mechanism.wrap",
    "بوريساسل_ميتشانيسمس_ديجيست_MD_5_ميتشانيسم_ونوراب": "puresasl.mechanisms.DigestMD5Mechanism.unwrap",
    "بوريساسل_ميتشانيسمس_كرام_MD_5_ميتشانيسم": "puresasl.mechanisms.CramMD5Mechanism",
    "بوريساسل_ميتشانيسمس_كرام_MD_5_ميتشانيسم_بروسيس": "puresasl.mechanisms.CramMD5Mechanism.process",
    "بوريساسل_ميتشانيسمس_كرام_MD_5_ميتشانيسم_ديسبوس": "puresasl.mechanisms.CramMD5Mechanism.dispose",
    "بوريساسل_ميتشانيسمس_كوت": "puresasl.mechanisms.quote",
    "بوريساسل_ميتشانيسمس_ميتشانيسم": "puresasl.mechanisms.Mechanism",
    "بوريساسل_ميتشانيسمس_ميتشانيسم_بروسيس": "puresasl.mechanisms.Mechanism.process",
    "بوريساسل_ميتشانيسمس_ميتشانيسم_ديسبوس": "puresasl.mechanisms.Mechanism.dispose",
    "بوريساسل_ميتشانيسمس_ميتشانيسم_وراب": "puresasl.mechanisms.Mechanism.wrap",
    "بوريساسل_ميتشانيسمس_ميتشانيسم_ونوراب": "puresasl.mechanisms.Mechanism.unwrap",
    "بوريساسل_ميتشانيسمس_يكستيرنال_ميتشانيسم": "puresasl.mechanisms.ExternalMechanism",
    "بوريساسل_ميتشانيسمس_يكستيرنال_ميتشانيسم_بروسيس": "puresasl.mechanisms.ExternalMechanism.process",
    "بوريساسل_ميتشانيسمس_يكستيرنال_ميتشانيسم_وراب": "puresasl.mechanisms.ExternalMechanism.wrap",
    "بوريساسل_ميتشانيسمس_يكستيرنال_ميتشانيسم_ونوراب": "puresasl.mechanisms.ExternalMechanism.unwrap",
}

PURE_SASL_CONSTS = {
    "بوريساسل_QOP_AUTH": "puresasl.QOP.AUTH",
    "بوريساسل_QOP_AUTH_CONF": "puresasl.QOP.AUTH_CONF",
    "بوريساسل_QOP_AUTH_INT": "puresasl.QOP.AUTH_INT",
    "بوريساسل_ميتشانيسمس_PY3": "puresasl.mechanisms.PY3",
}

IMPORT_MODULES = ['puresasl', 'puresasl.client', 'puresasl.mechanisms']
IMPORT_CHECK = r"(?<![\w.])(?:puresasl)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PURE_SASL_HELP = [
    "# pure_sasl - مكتبة puresasl للغة APL",
]

_PURE_SASL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pure_sasl_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PURE_SASL_CONSTS:
        return PURE_SASL_CONSTS[word]
    if word in PURE_SASL_FUNCS:
        return PURE_SASL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PURE_SASL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PURE_SASL_TOKEN.sub(_pure_sasl_replace, text)
