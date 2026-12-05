"""مولّد تلقائياً — مكتبة futurist لـ APL.

مكتبة futurist للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية futurist، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FUTURIST_FUNCS = {
    "فوتوريست_بيريوديكس_أبداً_اجين": "futurist.periodics.NeverAgain",
    "فوتوريست_بيريوديكس_بيريوديك": "futurist.periodics.periodic",
    "فوتوريست_بيريوديكس_بيريوديك_وركير": "futurist.periodics.PeriodicWorker",
    "فوتوريست_بيريوديكس_بيريوديك_وركير_أضف": "futurist.periodics.PeriodicWorker.add",
    "فوتوريست_بيريوديكس_بيريوديك_وركير_إنشاء": "futurist.periodics.PeriodicWorker.create",
    "فوتوريست_بيريوديكس_بيريوديك_وركير_إيقاف": "futurist.periodics.PeriodicWorker.stop",
    "فوتوريست_بيريوديكس_بيريوديك_وركير_انتظار": "futurist.periodics.PeriodicWorker.wait",
    "فوتوريست_بيريوديكس_بيريوديك_وركير_بدء": "futurist.periodics.PeriodicWorker.start",
    "فوتوريست_بيريوديكس_بيريوديك_وركير_بفورمات": "futurist.periodics.PeriodicWorker.pformat",
    "فوتوريست_بيريوديكس_بيريوديك_وركير_تكرار_واتشيرس": "futurist.periodics.PeriodicWorker.iter_watchers",
    "فوتوريست_بيريوديكس_بيريوديك_وركير_ريسيت": "futurist.periodics.PeriodicWorker.reset",
    "فوتوريست_بيريوديكس_هل_بيريوديك": "futurist.periodics.is_periodic",
    "فوتوريست_بيريوديكس_واتشير": "futurist.periodics.Watcher",
    "فوتوريست_بيريوديكس_ورك": "futurist.periodics.Work",
    "فوتوريست_بيريوديكس_يكسيستينج_يكسيكوتور": "futurist.periodics.ExistingExecutor",
    "فوتوريست_بيريوديكس_يكسيكوتور_فاكتوري": "futurist.periodics.ExecutorFactory",
    "فوتوريست_ريجيكتيون_ريجيكت_وهين_ريتشيد": "futurist.rejection.reject_when_reached",
    "فوتوريست_ويتيرس_انتظار_فور_أي": "futurist.waiters.wait_for_any",
    "فوتوريست_ويتيرس_انتظار_فور_كل": "futurist.waiters.wait_for_all",
    "فوتوريست_ويتيرس_دون_اند_نوت_دون_فوتوريس": "futurist.waiters.DoneAndNotDoneFutures",
}

FUTURIST_CONSTS = {
    "فوتوريست_بيريوديكس_TYPE_تشيكينج": "futurist.periodics.TYPE_CHECKING",
    "فوتوريست_بيريوديكس_بيريوديك_2": "futurist.periodics.PERIODIC",
    "فوتوريست_بيريوديكس_بيريوديك_وركير_MAX_LOOP_IDLE": "futurist.periodics.PeriodicWorker.MAX_LOOP_IDLE",
    "فوتوريست_بيريوديكس_يميديات": "futurist.periodics.IMMEDIATE",
    "فوتوريست_ريجيكتيون_TYPE_تشيكينج": "futurist.rejection.TYPE_CHECKING",
}

IMPORT_MODULES = ['futurist', 'futurist.periodics', 'futurist.rejection', 'futurist.waiters']
IMPORT_CHECK = r"(?<![\w.])(?:futurist)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FUTURIST_HELP = [
    "# futurist - مكتبة futurist للغة APL",
]

_FUTURIST_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _futurist_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FUTURIST_CONSTS:
        return FUTURIST_CONSTS[word]
    if word in FUTURIST_FUNCS:
        return FUTURIST_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FUTURIST_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FUTURIST_TOKEN.sub(_futurist_replace, text)
