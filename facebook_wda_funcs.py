"""مولّد تلقائياً — مكتبة facebook_wda لـ APL.

مكتبة wda للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية wda، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FACEBOOK_WDA_FUNCS = {
    "ودا_HTTP_ريكويست": "wda.HTTPRequest",
    "ودا_HTTP_سيسيون_ريكويست": "wda.HTTPSessionRequest",
    "ودا_USB_كلينت": "wda.USBClient",
    "ودا_أساس_كلينت": "wda.BaseClient",
    "ودا_أساس_كلينت_أغلق": "wda.BaseClient.close",
    "ودا_أساس_كلينت_اب_إيقاف": "wda.BaseClient.app_stop",
    "ودا_أساس_كلينت_اب_بدء": "wda.BaseClient.app_start",
    "ودا_أساس_كلينت_اب_تيرمينات": "wda.BaseClient.app_terminate",
    "ودا_أساس_كلينت_اب_حالة": "wda.BaseClient.app_state",
    "ودا_أساس_كلينت_اب_فعّل": "wda.BaseClient.app_activate",
    "ودا_أساس_كلينت_اب_قائمة": "wda.BaseClient.app_list",
    "ودا_أساس_كلينت_اب_كورينت": "wda.BaseClient.app_current",
    "ودا_أساس_كلينت_اب_لاونتش": "wda.BaseClient.app_launch",
    "ودا_أساس_كلينت_ابيوم_سيتينجس": "wda.BaseClient.appium_settings",
    "ودا_أساس_كلينت_افتح_ورل": "wda.BaseClient.open_url",
    "ودا_أساس_كلينت_اليبابا": "wda.BaseClient.alibaba",
    "ودا_أساس_كلينت_انتظار_ريدي": "wda.BaseClient.wait_ready",
    "ودا_أساس_كلينت_باتيري_معلومات": "wda.BaseClient.battery_info",
    "ودا_أساس_كلينت_بريس": "wda.BaseClient.press",
    "ودا_أساس_كلينت_بريس_دوراتيون": "wda.BaseClient.press_duration",
    "ودا_أساس_كلينت_بوندل_يد": "wda.BaseClient.bundle_id",
    "ودا_أساس_كلينت_تاب": "wda.BaseClient.tap",
    "ودا_أساس_كلينت_تاب_هولد": "wda.BaseClient.tap_hold",
    "ودا_أساس_كلينت_تاوباو": "wda.BaseClient.taobao",
    "ودا_أساس_كلينت_جلب_كليبورد": "wda.BaseClient.get_clipboard",
    "ودا_أساس_كلينت_داوبل_تاب": "wda.BaseClient.double_tap",
    "ودا_أساس_كلينت_ديفيك_معلومات": "wda.BaseClient.device_info",
    "ودا_أساس_كلينت_ريجيستير_رد_نداء": "wda.BaseClient.register_callback",
    "ودا_أساس_كلينت_ساورك": "wda.BaseClient.source",
    "ودا_أساس_كلينت_ستاتوس": "wda.BaseClient.status",
    "ودا_أساس_كلينت_سكال": "wda.BaseClient.scale",
    "ودا_أساس_كلينت_سكرينشوت": "wda.BaseClient.screenshot",
    "ودا_أساس_كلينت_سويب": "wda.BaseClient.swipe",
    "ودا_أساس_كلينت_سويب_دون": "wda.BaseClient.swipe_down",
    "ودا_أساس_كلينت_سويب_وب": "wda.BaseClient.swipe_up",
    "ودا_أساس_كلينت_سويب_يسار": "wda.BaseClient.swipe_left",
    "ودا_أساس_كلينت_سويب_يمين": "wda.BaseClient.swipe_right",
    "ودا_أساس_كلينت_سيري_فعّل": "wda.BaseClient.siri_activate",
    "ودا_أساس_كلينت_سيسيون": "wda.BaseClient.session",
    "ودا_أساس_كلينت_سيند_مفاتيح": "wda.BaseClient.send_keys",
    "ودا_أساس_كلينت_ضبط_اليرت_رد_نداء": "wda.BaseClient.set_alert_callback",
    "ودا_أساس_كلينت_ضبط_كليبورد": "wda.BaseClient.set_clipboard",
    "ودا_أساس_كلينت_عطّل": "wda.BaseClient.deactivate",
    "ودا_أساس_كلينت_قفل": "wda.BaseClient.lock",
    "ودا_أساس_كلينت_كسباث": "wda.BaseClient.xpath",
    "ودا_أساس_كلينت_كليك": "wda.BaseClient.click",
    "ودا_أساس_كلينت_كيبورد_ديسميس": "wda.BaseClient.keyboard_dismiss",
    "ودا_أساس_كلينت_لوكيد": "wda.BaseClient.locked",
    "ودا_أساس_كلينت_نافذة_حجم": "wda.BaseClient.window_size",
    "ودا_أساس_كلينت_نوم": "wda.BaseClient.sleep",
    "ودا_أساس_كلينت_هل_ريدي": "wda.BaseClient.is_ready",
    "ودا_أساس_كلينت_هوم": "wda.BaseClient.home",
    "ودا_أساس_كلينت_هيلثتشيك": "wda.BaseClient.healthcheck",
    "ودا_أساس_كلينت_ونريجيستير_رد_نداء": "wda.BaseClient.unregister_callback",
    "ودا_أساس_كلينت_ونلوك": "wda.BaseClient.unlock",
    "ودا_أساس_كلينت_يمبليسيتلي_انتظار": "wda.BaseClient.implicitly_wait",
    "ودا_اليرت": "wda.Alert",
    "ودا_اليرت_اكسيبت": "wda.Alert.accept",
    "ودا_اليرت_انتظار": "wda.Alert.wait",
    "ودا_اليرت_بوتونس": "wda.Alert.buttons",
    "ودا_اليرت_ديسميس": "wda.Alert.dismiss",
    "ودا_اليرت_ضبط_نص": "wda.Alert.set_text",
    "ودا_اليرت_كليك": "wda.Alert.click",
    "ودا_اليرت_كليك_يكسيستس": "wda.Alert.click_exists",
    "ودا_اليرت_واتش_اند_كليك": "wda.Alert.watch_and_click",
    "ودا_راوندينت": "wda.roundint",
    "ودا_رد_نداء": "wda.Callback",
    "ودا_ريكت": "wda.Rect",
    "ودا_ستاتوس": "wda.Status",
    "ودا_سيليكتور": "wda.Selector",
    "ودا_سيليكتور_انتظار": "wda.Selector.wait",
    "ودا_سيليكتور_انتظار_جون": "wda.Selector.wait_gone",
    "ودا_سيليكتور_تشيلد": "wda.Selector.child",
    "ودا_سيليكتور_جد_يليمينت_يدس": "wda.Selector.find_element_ids",
    "ودا_سيليكتور_جد_يليمينتس": "wda.Selector.find_elements",
    "ودا_سيليكتور_جلب": "wda.Selector.get",
    "ودا_سيليكتور_ضبط_مهلة": "wda.Selector.set_timeout",
    "ودا_سيليكتور_عدد": "wda.Selector.count",
    "ودا_سيليكتور_كليك": "wda.Selector.click",
    "ودا_سيليكتور_كليك_يكسيستس": "wda.Selector.click_exists",
    "ودا_كلينت": "wda.Client",
    "ودا_ناميدلوك": "wda.namedlock",
    "ودا_هتبدو": "wda.httpdo",
    "ودا_وتيلس_اتر_قاموس": "wda.utils.AttrDict",
    "ودا_وتيلس_حد_استدعاء_ديبث": "wda.utils.limit_call_depth",
    "ودا_وتيلس_كونفيرت": "wda.utils.convert",
    "ودا_وتيلس_ينجيكت_استدعاء": "wda.utils.inject_call",
    "ودا_ورلجوين": "wda.urljoin",
    "ودا_وسبموكس_HTTP_ريسبونس_غلاف": "wda.usbmux.HTTPResponseWrapper",
    "ودا_وسبموكس_HTTP_ريسبونس_غلاف_جسون": "wda.usbmux.HTTPResponseWrapper.json",
    "ودا_وسبموكس_HTTP_ريسبونس_غلاف_جيتكود": "wda.usbmux.HTTPResponseWrapper.getcode",
    "ودا_وسبموكس_بيوسبموكس_USB_موكس_HTTP_كونيكتيون": "wda.usbmux.pyusbmux.USBMuxHTTPConnection",
    "ودا_وسبموكس_بيوسبموكس_USB_موكس_HTTP_كونيكتيون_كونيكت": "wda.usbmux.pyusbmux.USBMuxHTTPConnection.connect",
    "ودا_وسبموكس_بيوسبموكس_إنشاء_موكس": "wda.usbmux.pyusbmux.create_mux",
    "ودا_وسبموكس_بيوسبموكس_بليست_موكس_كونيكتيون": "wda.usbmux.pyusbmux.PlistMuxConnection",
    "ودا_وسبموكس_بيوسبموكس_بليست_موكس_كونيكتيون_جلب_بويد": "wda.usbmux.pyusbmux.PlistMuxConnection.get_buid",
    "ودا_وسبموكس_بيوسبموكس_بليست_موكس_كونيكتيون_جلب_ديفيك_قائمة": "wda.usbmux.pyusbmux.PlistMuxConnection.get_device_list",
    "ودا_وسبموكس_بيوسبموكس_بليست_موكس_كونيكتيون_جلب_زوج_ريكورد": "wda.usbmux.pyusbmux.PlistMuxConnection.get_pair_record",
    "ودا_وسبموكس_بيوسبموكس_بليست_موكس_كونيكتيون_ساف_زوج_ريكورد": "wda.usbmux.pyusbmux.PlistMuxConnection.save_pair_record",
    "ودا_وسبموكس_بيوسبموكس_بليست_موكس_كونيكتيون_ليستين": "wda.usbmux.pyusbmux.PlistMuxConnection.listen",
    "ودا_وسبموكس_بيوسبموكس_بيناري_موكس_كونيكتيون": "wda.usbmux.pyusbmux.BinaryMuxConnection",
    "ودا_وسبموكس_بيوسبموكس_بيناري_موكس_كونيكتيون_جلب_ديفيك_قائمة": "wda.usbmux.pyusbmux.BinaryMuxConnection.get_device_list",
    "ودا_وسبموكس_بيوسبموكس_بيناري_موكس_كونيكتيون_ليستين": "wda.usbmux.pyusbmux.BinaryMuxConnection.listen",
    "ودا_وسبموكس_بيوسبموكس_ساف_تدفق_سوكيت": "wda.usbmux.pyusbmux.SafeStreamSocket",
    "ودا_وسبموكس_بيوسبموكس_ساف_تدفق_سوكيت_أغلق": "wda.usbmux.pyusbmux.SafeStreamSocket.close",
    "ودا_وسبموكس_بيوسبموكس_ساف_تدفق_سوكيت_اقرأ": "wda.usbmux.pyusbmux.SafeStreamSocket.read",
    "ودا_وسبموكس_بيوسبموكس_ساف_تدفق_سوكيت_اكتب": "wda.usbmux.pyusbmux.SafeStreamSocket.write",
    "ودا_وسبموكس_بيوسبموكس_ساف_تدفق_سوكيت_تيل": "wda.usbmux.pyusbmux.SafeStreamSocket.tell",
    "ودا_وسبموكس_بيوسبموكس_ساف_تدفق_سوكيت_ريكف": "wda.usbmux.pyusbmux.SafeStreamSocket.recv",
    "ودا_وسبموكس_بيوسبموكس_ساف_تدفق_سوكيت_سيتبلوكينج": "wda.usbmux.pyusbmux.SafeStreamSocket.setblocking",
    "ودا_وسبموكس_بيوسبموكس_ساف_تدفق_سوكيت_سيتيمياوت": "wda.usbmux.pyusbmux.SafeStreamSocket.settimeout",
    "ودا_وسبموكس_بيوسبموكس_ساف_تدفق_سوكيت_سيند": "wda.usbmux.pyusbmux.SafeStreamSocket.send",
    "ودا_وسبموكس_بيوسبموكس_سيليكت_ديفيسيس_حسب_كونيكتيون_نوع": "wda.usbmux.pyusbmux.select_devices_by_connection_type",
    "ودا_وسبموكس_بيوسبموكس_سيليكت_ديفيك": "wda.usbmux.pyusbmux.select_device",
    "ودا_وسبموكس_بيوسبموكس_قائمة_ديفيسيس": "wda.usbmux.pyusbmux.list_devices",
    "ودا_وسبموكس_بيوسبموكس_موكس_ديفيك": "wda.usbmux.pyusbmux.MuxDevice",
    "ودا_وسبموكس_بيوسبموكس_موكس_ديفيك_كونيكت": "wda.usbmux.pyusbmux.MuxDevice.connect",
    "ودا_وسبموكس_بيوسبموكس_موكس_ديفيك_ماك_هتب_كونيكتيون": "wda.usbmux.pyusbmux.MuxDevice.make_http_connection",
    "ودا_وسبموكس_بيوسبموكس_موكس_ديفيك_مطابقات_وديد": "wda.usbmux.pyusbmux.MuxDevice.matches_udid",
    "ودا_وسبموكس_بيوسبموكس_موكس_كونيكتيون": "wda.usbmux.pyusbmux.MuxConnection",
    "ودا_وسبموكس_بيوسبموكس_موكس_كونيكتيون_أغلق": "wda.usbmux.pyusbmux.MuxConnection.close",
    "ودا_وسبموكس_بيوسبموكس_موكس_كونيكتيون_إنشاء": "wda.usbmux.pyusbmux.MuxConnection.create",
    "ودا_وسبموكس_بيوسبموكس_موكس_كونيكتيون_إنشاء_وسبموكس_سوكيت": "wda.usbmux.pyusbmux.MuxConnection.create_usbmux_socket",
    "ودا_وسبموكس_بيوسبموكس_موكس_كونيكتيون_جلب_ديفيك_قائمة": "wda.usbmux.pyusbmux.MuxConnection.get_device_list",
    "ودا_وسبموكس_بيوسبموكس_موكس_كونيكتيون_كونيكت": "wda.usbmux.pyusbmux.MuxConnection.connect",
    "ودا_وسبموكس_فيتش": "wda.usbmux.fetch",
    "ودا_وسبموكس_هتب_إنشاء": "wda.usbmux.http_create",
    "ودا_وسبموكس_يكسيبتيونس_HTTP_خطأ": "wda.usbmux.exceptions.HTTPError",
    "ودا_وسبموكس_يكسيبتيونس_ارجومينت_خطأ": "wda.usbmux.exceptions.ArgumentError",
    "ودا_وسبموكس_يكسيبتيونس_باد_ديف_خطأ": "wda.usbmux.exceptions.BadDevError",
    "ودا_وسبموكس_يكسيبتيونس_باد_كوماند_خطأ": "wda.usbmux.exceptions.BadCommandError",
    "ودا_وسبموكس_يكسيبتيونس_موكس_خطأ": "wda.usbmux.exceptions.MuxError",
    "ودا_وسبموكس_يكسيبتيونس_موكس_فيرسيون_خطأ": "wda.usbmux.exceptions.MuxVersionError",
    "ودا_وسبموكس_يكسيبتيونس_موكس_كونيكت_إلى_وسبموكسد_خطأ": "wda.usbmux.exceptions.MuxConnectToUsbmuxdError",
    "ودا_وسبموكس_يكسيبتيونس_موكس_كونيكت_خطأ": "wda.usbmux.exceptions.MuxConnectError",
    "ودا_وسبموكس_يكسيبتيونس_نوت_بيريد_خطأ": "wda.usbmux.exceptions.NotPairedError",
    "ودا_يكسيبتيونس_WDA_باد_جاتيوي": "wda.exceptions.WDABadGateway",
    "ودا_يكسيبتيونس_WDA_بوسيبلي_كراشيد_خطأ": "wda.exceptions.WDAPossiblyCrashedError",
    "ودا_يكسيبتيونس_WDA_بوسيبلي_كراشيد_خطأ_تشيك": "wda.exceptions.WDAPossiblyCrashedError.check",
    "ودا_يكسيبتيونس_WDA_خطأ": "wda.exceptions.WDAError",
    "ودا_يكسيبتيونس_WDA_ريكويست_خطأ": "wda.exceptions.WDARequestError",
    "ودا_يكسيبتيونس_WDA_ستال_يليمينت_ريفيرينك_خطأ": "wda.exceptions.WDAStaleElementReferenceError",
    "ودا_يكسيبتيونس_WDA_ستال_يليمينت_ريفيرينك_خطأ_تشيك": "wda.exceptions.WDAStaleElementReferenceError.check",
    "ودا_يكسيبتيونس_WDA_كيبورد_نوت_بريسينت_خطأ": "wda.exceptions.WDAKeyboardNotPresentError",
    "ودا_يكسيبتيونس_WDA_كيبورد_نوت_بريسينت_خطأ_تشيك": "wda.exceptions.WDAKeyboardNotPresentError.check",
    "ودا_يكسيبتيونس_WDA_ونكنون_خطأ": "wda.exceptions.WDAUnknownError",
    "ودا_يكسيبتيونس_WDA_ونكنون_خطأ_تشيك": "wda.exceptions.WDAUnknownError.check",
    "ودا_يكسيبتيونس_WDA_يليمينت_نوت_ديسابير_خطأ": "wda.exceptions.WDAElementNotDisappearError",
    "ودا_يكسيبتيونس_WDA_يليمينت_نوت_فاوند_خطأ": "wda.exceptions.WDAElementNotFoundError",
    "ودا_يكسيبتيونس_WDA_يمبتي_ريسبونس_خطأ": "wda.exceptions.WDAEmptyResponseError",
    "ودا_يكسيبتيونس_WDA_ينفاليد_سيسيون_يد_خطأ": "wda.exceptions.WDAInvalidSessionIdError",
    "ودا_يكسيبتيونس_WDA_ينفاليد_سيسيون_يد_خطأ_تشيك": "wda.exceptions.WDAInvalidSessionIdError.check",
    "ودا_يكسيبتيونس_موكس_خطأ": "wda.exceptions.MuxError",
    "ودا_يكسيبتيونس_موكس_كونيكت_خطأ": "wda.exceptions.MuxConnectError",
    "ودا_يليمينت": "wda.Element",
    "ودا_يليمينت_امسح_نص": "wda.Element.clear_text",
    "ودا_يليمينت_بيكيروهيل_سيليكت": "wda.Element.pickerwheel_select",
    "ودا_يليمينت_بينتش": "wda.Element.pinch",
    "ودا_يليمينت_تاب": "wda.Element.tap",
    "ودا_يليمينت_تاب_هولد": "wda.Element.tap_hold",
    "ودا_يليمينت_سكرول": "wda.Element.scroll",
    "ودا_يليمينت_سيليكتيد": "wda.Element.selected",
    "ودا_يليمينت_ضبط_نص": "wda.Element.set_text",
    "ودا_يليمينت_كليك": "wda.Element.click",
}

FACEBOOK_WDA_CONSTS = {
    "ودا_DEBUG": "wda.DEBUG",
    "ودا_HTTP_مهلة": "wda.HTTP_TIMEOUT",
    "ودا_بورتريت": "wda.PORTRAIT",
    "ودا_بورتريت_وبسيديدون": "wda.PORTRAIT_UPSIDEDOWN",
    "ودا_ديفيك_WAIT_مهلة": "wda.DEVICE_WAIT_TIMEOUT",
    "ودا_رد_نداء_ERROR": "wda.Callback.ERROR",
    "ودا_رد_نداء_HTTP_ريكويست_AFTER": "wda.Callback.HTTP_REQUEST_AFTER",
    "ودا_رد_نداء_HTTP_ريكويست_قبل": "wda.Callback.HTTP_REQUEST_BEFORE",
    "ودا_رد_نداء_RET_ABORT": "wda.Callback.RET_ABORT",
    "ودا_رد_نداء_RET_RETRY": "wda.Callback.RET_RETRY",
    "ودا_رد_نداء_RET_كونتينوي": "wda.Callback.RET_CONTINUE",
    "ودا_ستاتوس_ERROR": "wda.Status.ERROR",
    "ودا_ستاتوس_ونكنون": "wda.Status.UNKNOWN",
    "ودا_لاندسكاب": "wda.LANDSCAPE",
    "ودا_لاندسكاب_RIGHT": "wda.LANDSCAPE_RIGHT",
    "ودا_وسبموكس_بيوسبموكس_موكس_كونيكتيون_وسبموكسد_PIPE": "wda.usbmux.pyusbmux.MuxConnection.USBMUXD_PIPE",
}

IMPORT_MODULES = ['wda', 'wda.exceptions', 'wda.usbmux', 'wda.usbmux.exceptions', 'wda.usbmux.pyusbmux', 'wda.utils']
IMPORT_CHECK = r"(?<![\w.])(?:wda)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FACEBOOK_WDA_HELP = [
    "# facebook_wda - مكتبة wda للغة APL",
]

_FACEBOOK_WDA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _facebook_wda_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FACEBOOK_WDA_CONSTS:
        return FACEBOOK_WDA_CONSTS[word]
    if word in FACEBOOK_WDA_FUNCS:
        return FACEBOOK_WDA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FACEBOOK_WDA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FACEBOOK_WDA_TOKEN.sub(_facebook_wda_replace, text)
