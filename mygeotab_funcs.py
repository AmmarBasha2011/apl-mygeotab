"""مولّد تلقائياً — مكتبة mygeotab لـ APL.

مكتبة mygeotab للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mygeotab، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MYGEOTAB_FUNCS = {
    "ميجيوتاب_ابي_API": "mygeotab.api.API",
    "ميجيوتاب_ابي_API_أضف": "mygeotab.api.API.add",
    "ميجيوتاب_ابي_API_احذف": "mygeotab.api.API.remove",
    "ميجيوتاب_ابي_API_استدعاء": "mygeotab.api.API.call",
    "ميجيوتاب_ابي_API_اوثينتيكات": "mygeotab.api.API.authenticate",
    "ميجيوتاب_ابي_API_جلب": "mygeotab.api.API.get",
    "ميجيوتاب_ابي_API_ضبط": "mygeotab.api.API.set",
    "ميجيوتاب_ابي_API_فروم_كريدينتيالس": "mygeotab.api.API.from_credentials",
    "ميجيوتاب_ابي_API_مولتي_استدعاء": "mygeotab.api.API.multi_call",
    "ميجيوتاب_ابي_اسينك_API": "mygeotab.api_async.API",
    "ميجيوتاب_ابي_اسينك_API_أضف_اسينك": "mygeotab.api_async.API.add_async",
    "ميجيوتاب_ابي_اسينك_API_احذف_اسينك": "mygeotab.api_async.API.remove_async",
    "ميجيوتاب_ابي_اسينك_API_استدعاء_اسينك": "mygeotab.api_async.API.call_async",
    "ميجيوتاب_ابي_اسينك_API_جلب_اسينك": "mygeotab.api_async.API.get_async",
    "ميجيوتاب_ابي_اسينك_API_ضبط_اسينك": "mygeotab.api_async.API.set_async",
    "ميجيوتاب_ابي_اسينك_API_فروم_كريدينتيالس": "mygeotab.api_async.API.from_credentials",
    "ميجيوتاب_ابي_اسينك_API_مولتي_استدعاء_اسينك": "mygeotab.api_async.API.multi_call_async",
    "ميجيوتاب_ابي_اسينك_سيرفير_استدعاء_اسينك": "mygeotab.api_async.server_call_async",
    "ميجيوتاب_ابي_جلب_ابي_ورل": "mygeotab.api.get_api_url",
    "ميجيوتاب_ابي_جلب_هيديرس": "mygeotab.api.get_headers",
    "ميجيوتاب_ابي_جيوتاب_HTTP_ادابتير": "mygeotab.api.GeotabHTTPAdapter",
    "ميجيوتاب_ابي_جيوتاب_HTTP_ادابتير_ينيت_بولماناجير": "mygeotab.api.GeotabHTTPAdapter.init_poolmanager",
    "ميجيوتاب_ابي_سيرفير_استدعاء": "mygeotab.api.server_call",
    "ميجيوتاب_ابي_كريدينتيالس": "mygeotab.api.Credentials",
    "ميجيوتاب_ابي_كريدينتيالس_جلب_بارام": "mygeotab.api.Credentials.get_param",
    "ميجيوتاب_التيتود_داس_ديفينيتيون_داس_جلب_جوب_ستاتوس_نتيجة": "mygeotab.altitude.daas_definition.DaasGetJobStatusResult",
    "ميجيوتاب_التيتود_داس_ديفينيتيون_داس_جلب_جوب_ستاتوس_نتيجة_يملك_فينيشيد": "mygeotab.altitude.daas_definition.DaasGetJobStatusResult.has_finished",
    "ميجيوتاب_التيتود_داس_ديفينيتيون_داس_جلب_كويري_نتيجة": "mygeotab.altitude.daas_definition.DaasGetQueryResult",
    "ميجيوتاب_التيتود_داس_ديفينيتيون_داس_خطأ": "mygeotab.altitude.daas_definition.DaasError",
    "ميجيوتاب_التيتود_داس_ديفينيتيون_داس_نتيجة": "mygeotab.altitude.daas_definition.DaasResult",
    "ميجيوتاب_التيتود_غلاف_التيتود_API": "mygeotab.altitude.wrapper.AltitudeAPI",
    "ميجيوتاب_التيتود_غلاف_التيتود_API_إنشاء_جوب": "mygeotab.altitude.wrapper.AltitudeAPI.create_job",
    "ميجيوتاب_التيتود_غلاف_التيتود_API_استدعاء_ابي": "mygeotab.altitude.wrapper.AltitudeAPI.call_api",
    "ميجيوتاب_التيتود_غلاف_التيتود_API_انتظار_فور_جوب_إلى_كومبليت": "mygeotab.altitude.wrapper.AltitudeAPI.wait_for_job_to_complete",
    "ميجيوتاب_التيتود_غلاف_التيتود_API_تشيك_جوب_ستاتوس": "mygeotab.altitude.wrapper.AltitudeAPI.check_job_status",
    "ميجيوتاب_التيتود_غلاف_التيتود_API_جلب_بيانات": "mygeotab.altitude.wrapper.AltitudeAPI.get_data",
    "ميجيوتاب_التيتود_غلاف_التيتود_API_دو": "mygeotab.altitude.wrapper.AltitudeAPI.do",
    "ميجيوتاب_التيتود_غلاف_التيتود_API_فيتش_بيانات": "mygeotab.altitude.wrapper.AltitudeAPI.fetch_data",
    "ميجيوتاب_باراميتيرس_كاميلكاسيفي_باراميتيرس": "mygeotab.parameters.camelcaseify_parameters",
    "ميجيوتاب_باراميتيرس_كونفيرت_جلب_باراميتيرس": "mygeotab.parameters.convert_get_parameters",
    "ميجيوتاب_داتيس_فورمات_يسو_تاريخ_ووقت": "mygeotab.dates.format_iso_datetime",
    "ميجيوتاب_داتيس_لوكاليز_تاريخ_ووقت": "mygeotab.dates.localize_datetime",
    "ميجيوتاب_سيرياليزيرس_جسون_ديسيرياليز": "mygeotab.serializers.json_deserialize",
    "ميجيوتاب_سيرياليزيرس_جسون_سيرياليز": "mygeotab.serializers.json_serialize",
    "ميجيوتاب_سيرياليزيرس_وبجيكت_ديسيرياليزير": "mygeotab.serializers.object_deserializer",
    "ميجيوتاب_سيرياليزيرس_وبجيكت_سيرياليزير": "mygeotab.serializers.object_serializer",
    "ميجيوتاب_كلي_سيسيون": "mygeotab.cli.Session",
    "ميجيوتاب_كلي_سيسيون_جلب_ابي": "mygeotab.cli.Session.get_api",
    "ميجيوتاب_كلي_سيسيون_جلب_سيسيونس": "mygeotab.cli.Session.get_sessions",
    "ميجيوتاب_كلي_سيسيون_حمّل": "mygeotab.cli.Session.load",
    "ميجيوتاب_كلي_سيسيون_ساف": "mygeotab.cli.Session.save",
    "ميجيوتاب_كلي_سيسيون_سيسيون_ناميس": "mygeotab.cli.Session.session_names",
    "ميجيوتاب_كلي_سيسيون_لوجاوت": "mygeotab.cli.Session.logout",
    "ميجيوتاب_كلي_سيسيون_لوجين": "mygeotab.cli.Session.login",
    "ميجيوتاب_كلي_قائمة_اكتيف_سيسيونس": "mygeotab.cli.list_active_sessions",
    "ميجيوتاب_كلي_لوجين": "mygeotab.cli.login",
    "ميجيوتاب_يكست_فيد_بيانات_فيد": "mygeotab.ext.feed.DataFeed",
    "ميجيوتاب_يكست_فيد_بيانات_فيد_بدء": "mygeotab.ext.feed.DataFeed.start",
    "ميجيوتاب_يكست_فيد_بيانات_فيد_ليستينير": "mygeotab.ext.feed.DataFeedListener",
    "ميجيوتاب_يكست_فيد_بيانات_فيد_ليستينير_عند_بيانات": "mygeotab.ext.feed.DataFeedListener.on_data",
    "ميجيوتاب_يكست_فيد_بيانات_فيد_ليستينير_عند_خطأ": "mygeotab.ext.feed.DataFeedListener.on_error",
    "ميجيوتاب_يكست_ينتيتيليست_API": "mygeotab.ext.entitylist.API",
    "ميجيوتاب_يكست_ينتيتيليست_API_جلب": "mygeotab.ext.entitylist.API.get",
    "ميجيوتاب_يكست_ينتيتيليست_ينتيتي_قائمة": "mygeotab.ext.entitylist.EntityList",
    "ميجيوتاب_يكست_ينتيتيليست_ينتيتي_قائمة_إلى_داتافرام": "mygeotab.ext.entitylist.EntityList.to_dataframe",
    "ميجيوتاب_يكست_ينتيتيليست_ينتيتي_قائمة_رتّب_حسب": "mygeotab.ext.entitylist.EntityList.sort_by",
    "ميجيوتاب_يكسيبتيونس_اوثينتيكاتيون_استثناء": "mygeotab.exceptions.AuthenticationException",
    "ميجيوتاب_يكسيبتيونس_مهلة_استثناء": "mygeotab.exceptions.TimeoutException",
    "ميجيوتاب_يكسيبتيونس_مي_جيوتاب_استثناء": "mygeotab.exceptions.MyGeotabException",
}

MYGEOTAB_CONSTS = {
    "ميجيوتاب_ابي_اسينك_افتراضي_مهلة": "mygeotab.api_async.DEFAULT_TIMEOUT",
    "ميجيوتاب_ابي_افتراضي_مهلة": "mygeotab.api.DEFAULT_TIMEOUT",
    "ميجيوتاب_التيتود_غلاف_افتراضي_مهلة": "mygeotab.altitude.wrapper.DEFAULT_TIMEOUT",
    "ميجيوتاب_التيتود_غلاف_التيتود_PROXY_سيرفير": "mygeotab.altitude.wrapper.ALTITUDE_PROXY_SERVER",
    "ميجيوتاب_سيرياليزيرس_تاريخ_ووقت_MODE": "mygeotab.serializers.DATETIME_MODE",
}

IMPORT_MODULES = ['mygeotab', 'mygeotab.altitude.daas_definition', 'mygeotab.altitude.wrapper', 'mygeotab.api', 'mygeotab.api_async', 'mygeotab.cli', 'mygeotab.dates', 'mygeotab.exceptions', 'mygeotab.ext.entitylist', 'mygeotab.ext.feed', 'mygeotab.parameters', 'mygeotab.serializers']
IMPORT_CHECK = r"(?<![\w.])(?:mygeotab)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MYGEOTAB_HELP = [
    "# mygeotab - مكتبة mygeotab للغة APL",
]

_MYGEOTAB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mygeotab_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MYGEOTAB_CONSTS:
        return MYGEOTAB_CONSTS[word]
    if word in MYGEOTAB_FUNCS:
        return MYGEOTAB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MYGEOTAB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MYGEOTAB_TOKEN.sub(_mygeotab_replace, text)
