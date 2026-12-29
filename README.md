Last updated: 2026-12-11

# مكتبة facebook_wda للغة APL

مكتبة wda للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `wda`.

## التثبيت

```
عمار مكتبة تحميل facebook_wda
```

أو من داخل مشروعك:

```apl
استورد wda
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `wda`، فلازم تكون متسطبة:

```
pip install facebook-wda
```

## الكلمات اللي بتضيفها

**180 عنصراً عربياً** (الدوال: 164، الثوابت: 16).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ودا_HTTP_ريكويست` | `wda.HTTPRequest` | دالة |
| `ودا_HTTP_سيسيون_ريكويست` | `wda.HTTPSessionRequest` | دالة |
| `ودا_USB_كلينت` | `wda.USBClient` | دالة |
| `ودا_أساس_كلينت` | `wda.BaseClient` | دالة |
| `ودا_أساس_كلينت_أغلق` | `wda.BaseClient.close` | دالة |
| `ودا_أساس_كلينت_اب_إيقاف` | `wda.BaseClient.app_stop` | دالة |
| `ودا_أساس_كلينت_اب_بدء` | `wda.BaseClient.app_start` | دالة |
| `ودا_أساس_كلينت_اب_تيرمينات` | `wda.BaseClient.app_terminate` | دالة |
| `ودا_أساس_كلينت_اب_حالة` | `wda.BaseClient.app_state` | دالة |
| `ودا_أساس_كلينت_اب_فعّل` | `wda.BaseClient.app_activate` | دالة |
| `ودا_أساس_كلينت_اب_قائمة` | `wda.BaseClient.app_list` | دالة |
| `ودا_أساس_كلينت_اب_كورينت` | `wda.BaseClient.app_current` | دالة |
| `ودا_أساس_كلينت_اب_لاونتش` | `wda.BaseClient.app_launch` | دالة |
| `ودا_أساس_كلينت_ابيوم_سيتينجس` | `wda.BaseClient.appium_settings` | دالة |
| `ودا_أساس_كلينت_افتح_ورل` | `wda.BaseClient.open_url` | دالة |
| `ودا_أساس_كلينت_اليبابا` | `wda.BaseClient.alibaba` | دالة |
| `ودا_أساس_كلينت_انتظار_ريدي` | `wda.BaseClient.wait_ready` | دالة |
| `ودا_أساس_كلينت_باتيري_معلومات` | `wda.BaseClient.battery_info` | دالة |
| `ودا_أساس_كلينت_بريس` | `wda.BaseClient.press` | دالة |
| `ودا_أساس_كلينت_بريس_دوراتيون` | `wda.BaseClient.press_duration` | دالة |
| `ودا_أساس_كلينت_بوندل_يد` | `wda.BaseClient.bundle_id` | دالة |
| `ودا_أساس_كلينت_تاب` | `wda.BaseClient.tap` | دالة |
| `ودا_أساس_كلينت_تاب_هولد` | `wda.BaseClient.tap_hold` | دالة |
| `ودا_أساس_كلينت_تاوباو` | `wda.BaseClient.taobao` | دالة |
| `ودا_أساس_كلينت_جلب_كليبورد` | `wda.BaseClient.get_clipboard` | دالة |
| `ودا_أساس_كلينت_داوبل_تاب` | `wda.BaseClient.double_tap` | دالة |
| `ودا_أساس_كلينت_ديفيك_معلومات` | `wda.BaseClient.device_info` | دالة |
| `ودا_أساس_كلينت_ريجيستير_رد_نداء` | `wda.BaseClient.register_callback` | دالة |
| `ودا_أساس_كلينت_ساورك` | `wda.BaseClient.source` | دالة |
| `ودا_أساس_كلينت_ستاتوس` | `wda.BaseClient.status` | دالة |
| `ودا_أساس_كلينت_سكال` | `wda.BaseClient.scale` | دالة |
| `ودا_أساس_كلينت_سكرينشوت` | `wda.BaseClient.screenshot` | دالة |
| `ودا_أساس_كلينت_سويب` | `wda.BaseClient.swipe` | دالة |
| `ودا_أساس_كلينت_سويب_دون` | `wda.BaseClient.swipe_down` | دالة |
| `ودا_أساس_كلينت_سويب_وب` | `wda.BaseClient.swipe_up` | دالة |
| `ودا_أساس_كلينت_سويب_يسار` | `wda.BaseClient.swipe_left` | دالة |
| `ودا_أساس_كلينت_سويب_يمين` | `wda.BaseClient.swipe_right` | دالة |
| `ودا_أساس_كلينت_سيري_فعّل` | `wda.BaseClient.siri_activate` | دالة |
| `ودا_أساس_كلينت_سيسيون` | `wda.BaseClient.session` | دالة |
| `ودا_أساس_كلينت_سيند_مفاتيح` | `wda.BaseClient.send_keys` | دالة |
| `ودا_أساس_كلينت_ضبط_اليرت_رد_نداء` | `wda.BaseClient.set_alert_callback` | دالة |
| `ودا_أساس_كلينت_ضبط_كليبورد` | `wda.BaseClient.set_clipboard` | دالة |
| `ودا_أساس_كلينت_عطّل` | `wda.BaseClient.deactivate` | دالة |
| `ودا_أساس_كلينت_قفل` | `wda.BaseClient.lock` | دالة |
| `ودا_أساس_كلينت_كسباث` | `wda.BaseClient.xpath` | دالة |
| `ودا_أساس_كلينت_كليك` | `wda.BaseClient.click` | دالة |
| `ودا_أساس_كلينت_كيبورد_ديسميس` | `wda.BaseClient.keyboard_dismiss` | دالة |
| `ودا_أساس_كلينت_لوكيد` | `wda.BaseClient.locked` | دالة |
| `ودا_أساس_كلينت_نافذة_حجم` | `wda.BaseClient.window_size` | دالة |
| `ودا_أساس_كلينت_نوم` | `wda.BaseClient.sleep` | دالة |
| `ودا_أساس_كلينت_هل_ريدي` | `wda.BaseClient.is_ready` | دالة |
| `ودا_أساس_كلينت_هوم` | `wda.BaseClient.home` | دالة |
| `ودا_أساس_كلينت_هيلثتشيك` | `wda.BaseClient.healthcheck` | دالة |
| `ودا_أساس_كلينت_ونريجيستير_رد_نداء` | `wda.BaseClient.unregister_callback` | دالة |
| `ودا_أساس_كلينت_ونلوك` | `wda.BaseClient.unlock` | دالة |
| `ودا_أساس_كلينت_يمبليسيتلي_انتظار` | `wda.BaseClient.implicitly_wait` | دالة |
| `ودا_اليرت` | `wda.Alert` | دالة |
| `ودا_اليرت_اكسيبت` | `wda.Alert.accept` | دالة |
| `ودا_اليرت_انتظار` | `wda.Alert.wait` | دالة |
| `ودا_اليرت_بوتونس` | `wda.Alert.buttons` | دالة |
| `ودا_اليرت_ديسميس` | `wda.Alert.dismiss` | دالة |
| `ودا_اليرت_ضبط_نص` | `wda.Alert.set_text` | دالة |
| `ودا_اليرت_كليك` | `wda.Alert.click` | دالة |
| `ودا_اليرت_كليك_يكسيستس` | `wda.Alert.click_exists` | دالة |
| `ودا_اليرت_واتش_اند_كليك` | `wda.Alert.watch_and_click` | دالة |
| `ودا_راوندينت` | `wda.roundint` | دالة |
| `ودا_رد_نداء` | `wda.Callback` | دالة |
| `ودا_ريكت` | `wda.Rect` | دالة |
| `ودا_ستاتوس` | `wda.Status` | دالة |
| `ودا_سيليكتور` | `wda.Selector` | دالة |
| `ودا_سيليكتور_انتظار` | `wda.Selector.wait` | دالة |
| `ودا_سيليكتور_انتظار_جون` | `wda.Selector.wait_gone` | دالة |
| `ودا_سيليكتور_تشيلد` | `wda.Selector.child` | دالة |
| `ودا_سيليكتور_جد_يليمينت_يدس` | `wda.Selector.find_element_ids` | دالة |
| `ودا_سيليكتور_جد_يليمينتس` | `wda.Selector.find_elements` | دالة |
| `ودا_سيليكتور_جلب` | `wda.Selector.get` | دالة |
| `ودا_سيليكتور_ضبط_مهلة` | `wda.Selector.set_timeout` | دالة |
| `ودا_سيليكتور_عدد` | `wda.Selector.count` | دالة |
| `ودا_سيليكتور_كليك` | `wda.Selector.click` | دالة |
| `ودا_سيليكتور_كليك_يكسيستس` | `wda.Selector.click_exists` | دالة |
| `ودا_كلينت` | `wda.Client` | دالة |
| `ودا_ناميدلوك` | `wda.namedlock` | دالة |
| `ودا_هتبدو` | `wda.httpdo` | دالة |
| `ودا_وتيلس_اتر_قاموس` | `wda.utils.AttrDict` | دالة |
| `ودا_وتيلس_حد_استدعاء_ديبث` | `wda.utils.limit_call_depth` | دالة |
| `ودا_وتيلس_كونفيرت` | `wda.utils.convert` | دالة |
| `ودا_وتيلس_ينجيكت_استدعاء` | `wda.utils.inject_call` | دالة |
| `ودا_ورلجوين` | `wda.urljoin` | دالة |
| `ودا_وسبموكس_HTTP_ريسبونس_غلاف` | `wda.usbmux.HTTPResponseWrapper` | دالة |
| `ودا_وسبموكس_HTTP_ريسبونس_غلاف_جسون` | `wda.usbmux.HTTPResponseWrapper.json` | دالة |
| `ودا_وسبموكس_HTTP_ريسبونس_غلاف_جيتكود` | `wda.usbmux.HTTPResponseWrapper.getcode` | دالة |
| `ودا_وسبموكس_بيوسبموكس_USB_موكس_HTTP_كونيكتيون` | `wda.usbmux.pyusbmux.USBMuxHTTPConnection` | دالة |
| `ودا_وسبموكس_بيوسبموكس_USB_موكس_HTTP_كونيكتيون_كونيكت` | `wda.usbmux.pyusbmux.USBMuxHTTPConnection.connect` | دالة |
| `ودا_وسبموكس_بيوسبموكس_إنشاء_موكس` | `wda.usbmux.pyusbmux.create_mux` | دالة |
| `ودا_وسبموكس_بيوسبموكس_بليست_موكس_كونيكتيون` | `wda.usbmux.pyusbmux.PlistMuxConnection` | دالة |
| `ودا_وسبموكس_بيوسبموكس_بليست_موكس_كونيكتيون_جلب_بويد` | `wda.usbmux.pyusbmux.PlistMuxConnection.get_buid` | دالة |
| `ودا_وسبموكس_بيوسبموكس_بليست_موكس_كونيكتيون_جلب_ديفيك_قائمة` | `wda.usbmux.pyusbmux.PlistMuxConnection.get_device_list` | دالة |
| `ودا_وسبموكس_بيوسبموكس_بليست_موكس_كونيكتيون_جلب_زوج_ريكورد` | `wda.usbmux.pyusbmux.PlistMuxConnection.get_pair_record` | دالة |
| `ودا_وسبموكس_بيوسبموكس_بليست_موكس_كونيكتيون_ساف_زوج_ريكورد` | `wda.usbmux.pyusbmux.PlistMuxConnection.save_pair_record` | دالة |
| `ودا_وسبموكس_بيوسبموكس_بليست_موكس_كونيكتيون_ليستين` | `wda.usbmux.pyusbmux.PlistMuxConnection.listen` | دالة |
| `ودا_وسبموكس_بيوسبموكس_بيناري_موكس_كونيكتيون` | `wda.usbmux.pyusbmux.BinaryMuxConnection` | دالة |
| `ودا_وسبموكس_بيوسبموكس_بيناري_موكس_كونيكتيون_جلب_ديفيك_قائمة` | `wda.usbmux.pyusbmux.BinaryMuxConnection.get_device_list` | دالة |
| `ودا_وسبموكس_بيوسبموكس_بيناري_موكس_كونيكتيون_ليستين` | `wda.usbmux.pyusbmux.BinaryMuxConnection.listen` | دالة |
| `ودا_وسبموكس_بيوسبموكس_ساف_تدفق_سوكيت` | `wda.usbmux.pyusbmux.SafeStreamSocket` | دالة |
| `ودا_وسبموكس_بيوسبموكس_ساف_تدفق_سوكيت_أغلق` | `wda.usbmux.pyusbmux.SafeStreamSocket.close` | دالة |
| `ودا_وسبموكس_بيوسبموكس_ساف_تدفق_سوكيت_اقرأ` | `wda.usbmux.pyusbmux.SafeStreamSocket.read` | دالة |
| `ودا_وسبموكس_بيوسبموكس_ساف_تدفق_سوكيت_اكتب` | `wda.usbmux.pyusbmux.SafeStreamSocket.write` | دالة |
| `ودا_وسبموكس_بيوسبموكس_ساف_تدفق_سوكيت_تيل` | `wda.usbmux.pyusbmux.SafeStreamSocket.tell` | دالة |
| `ودا_وسبموكس_بيوسبموكس_ساف_تدفق_سوكيت_ريكف` | `wda.usbmux.pyusbmux.SafeStreamSocket.recv` | دالة |
| `ودا_وسبموكس_بيوسبموكس_ساف_تدفق_سوكيت_سيتبلوكينج` | `wda.usbmux.pyusbmux.SafeStreamSocket.setblocking` | دالة |
| `ودا_وسبموكس_بيوسبموكس_ساف_تدفق_سوكيت_سيتيمياوت` | `wda.usbmux.pyusbmux.SafeStreamSocket.settimeout` | دالة |
| `ودا_وسبموكس_بيوسبموكس_ساف_تدفق_سوكيت_سيند` | `wda.usbmux.pyusbmux.SafeStreamSocket.send` | دالة |
| `ودا_وسبموكس_بيوسبموكس_سيليكت_ديفيسيس_حسب_كونيكتيون_نوع` | `wda.usbmux.pyusbmux.select_devices_by_connection_type` | دالة |
| `ودا_وسبموكس_بيوسبموكس_سيليكت_ديفيك` | `wda.usbmux.pyusbmux.select_device` | دالة |
| `ودا_وسبموكس_بيوسبموكس_قائمة_ديفيسيس` | `wda.usbmux.pyusbmux.list_devices` | دالة |
| `ودا_وسبموكس_بيوسبموكس_موكس_ديفيك` | `wda.usbmux.pyusbmux.MuxDevice` | دالة |
| `ودا_وسبموكس_بيوسبموكس_موكس_ديفيك_كونيكت` | `wda.usbmux.pyusbmux.MuxDevice.connect` | دالة |
| `ودا_وسبموكس_بيوسبموكس_موكس_ديفيك_ماك_هتب_كونيكتيون` | `wda.usbmux.pyusbmux.MuxDevice.make_http_connection` | دالة |
| `ودا_وسبموكس_بيوسبموكس_موكس_ديفيك_مطابقات_وديد` | `wda.usbmux.pyusbmux.MuxDevice.matches_udid` | دالة |
| `ودا_وسبموكس_بيوسبموكس_موكس_كونيكتيون` | `wda.usbmux.pyusbmux.MuxConnection` | دالة |
| `ودا_وسبموكس_بيوسبموكس_موكس_كونيكتيون_أغلق` | `wda.usbmux.pyusbmux.MuxConnection.close` | دالة |
| `ودا_وسبموكس_بيوسبموكس_موكس_كونيكتيون_إنشاء` | `wda.usbmux.pyusbmux.MuxConnection.create` | دالة |
| `ودا_وسبموكس_بيوسبموكس_موكس_كونيكتيون_إنشاء_وسبموكس_سوكيت` | `wda.usbmux.pyusbmux.MuxConnection.create_usbmux_socket` | دالة |
| `ودا_وسبموكس_بيوسبموكس_موكس_كونيكتيون_جلب_ديفيك_قائمة` | `wda.usbmux.pyusbmux.MuxConnection.get_device_list` | دالة |
| `ودا_وسبموكس_بيوسبموكس_موكس_كونيكتيون_كونيكت` | `wda.usbmux.pyusbmux.MuxConnection.connect` | دالة |
| `ودا_وسبموكس_فيتش` | `wda.usbmux.fetch` | دالة |
| `ودا_وسبموكس_هتب_إنشاء` | `wda.usbmux.http_create` | دالة |
| `ودا_وسبموكس_يكسيبتيونس_HTTP_خطأ` | `wda.usbmux.exceptions.HTTPError` | دالة |
| `ودا_وسبموكس_يكسيبتيونس_ارجومينت_خطأ` | `wda.usbmux.exceptions.ArgumentError` | دالة |
| `ودا_وسبموكس_يكسيبتيونس_باد_ديف_خطأ` | `wda.usbmux.exceptions.BadDevError` | دالة |
| `ودا_وسبموكس_يكسيبتيونس_باد_كوماند_خطأ` | `wda.usbmux.exceptions.BadCommandError` | دالة |
| `ودا_وسبموكس_يكسيبتيونس_موكس_خطأ` | `wda.usbmux.exceptions.MuxError` | دالة |
| `ودا_وسبموكس_يكسيبتيونس_موكس_فيرسيون_خطأ` | `wda.usbmux.exceptions.MuxVersionError` | دالة |
| `ودا_وسبموكس_يكسيبتيونس_موكس_كونيكت_إلى_وسبموكسد_خطأ` | `wda.usbmux.exceptions.MuxConnectToUsbmuxdError` | دالة |
| `ودا_وسبموكس_يكسيبتيونس_موكس_كونيكت_خطأ` | `wda.usbmux.exceptions.MuxConnectError` | دالة |
| `ودا_وسبموكس_يكسيبتيونس_نوت_بيريد_خطأ` | `wda.usbmux.exceptions.NotPairedError` | دالة |
| `ودا_يكسيبتيونس_WDA_باد_جاتيوي` | `wda.exceptions.WDABadGateway` | دالة |
| `ودا_يكسيبتيونس_WDA_بوسيبلي_كراشيد_خطأ` | `wda.exceptions.WDAPossiblyCrashedError` | دالة |
| `ودا_يكسيبتيونس_WDA_بوسيبلي_كراشيد_خطأ_تشيك` | `wda.exceptions.WDAPossiblyCrashedError.check` | دالة |
| `ودا_يكسيبتيونس_WDA_خطأ` | `wda.exceptions.WDAError` | دالة |
| `ودا_يكسيبتيونس_WDA_ريكويست_خطأ` | `wda.exceptions.WDARequestError` | دالة |
| `ودا_يكسيبتيونس_WDA_ستال_يليمينت_ريفيرينك_خطأ` | `wda.exceptions.WDAStaleElementReferenceError` | دالة |
| `ودا_يكسيبتيونس_WDA_ستال_يليمينت_ريفيرينك_خطأ_تشيك` | `wda.exceptions.WDAStaleElementReferenceError.check` | دالة |
| `ودا_يكسيبتيونس_WDA_كيبورد_نوت_بريسينت_خطأ` | `wda.exceptions.WDAKeyboardNotPresentError` | دالة |
| `ودا_يكسيبتيونس_WDA_كيبورد_نوت_بريسينت_خطأ_تشيك` | `wda.exceptions.WDAKeyboardNotPresentError.check` | دالة |
| `ودا_يكسيبتيونس_WDA_ونكنون_خطأ` | `wda.exceptions.WDAUnknownError` | دالة |
| `ودا_يكسيبتيونس_WDA_ونكنون_خطأ_تشيك` | `wda.exceptions.WDAUnknownError.check` | دالة |
| `ودا_يكسيبتيونس_WDA_يليمينت_نوت_ديسابير_خطأ` | `wda.exceptions.WDAElementNotDisappearError` | دالة |
| `ودا_يكسيبتيونس_WDA_يليمينت_نوت_فاوند_خطأ` | `wda.exceptions.WDAElementNotFoundError` | دالة |
| `ودا_يكسيبتيونس_WDA_يمبتي_ريسبونس_خطأ` | `wda.exceptions.WDAEmptyResponseError` | دالة |
| `ودا_يكسيبتيونس_WDA_ينفاليد_سيسيون_يد_خطأ` | `wda.exceptions.WDAInvalidSessionIdError` | دالة |
| `ودا_يكسيبتيونس_WDA_ينفاليد_سيسيون_يد_خطأ_تشيك` | `wda.exceptions.WDAInvalidSessionIdError.check` | دالة |
| `ودا_يكسيبتيونس_موكس_خطأ` | `wda.exceptions.MuxError` | دالة |
| `ودا_يكسيبتيونس_موكس_كونيكت_خطأ` | `wda.exceptions.MuxConnectError` | دالة |
| `ودا_يليمينت` | `wda.Element` | دالة |
| `ودا_يليمينت_امسح_نص` | `wda.Element.clear_text` | دالة |
| `ودا_يليمينت_بيكيروهيل_سيليكت` | `wda.Element.pickerwheel_select` | دالة |
| `ودا_يليمينت_بينتش` | `wda.Element.pinch` | دالة |
| `ودا_يليمينت_تاب` | `wda.Element.tap` | دالة |
| `ودا_يليمينت_تاب_هولد` | `wda.Element.tap_hold` | دالة |
| `ودا_يليمينت_سكرول` | `wda.Element.scroll` | دالة |
| `ودا_يليمينت_سيليكتيد` | `wda.Element.selected` | دالة |
| `ودا_يليمينت_ضبط_نص` | `wda.Element.set_text` | دالة |
| `ودا_يليمينت_كليك` | `wda.Element.click` | دالة |
| `ودا_DEBUG` | `wda.DEBUG` | ثابت |
| `ودا_HTTP_مهلة` | `wda.HTTP_TIMEOUT` | ثابت |
| `ودا_بورتريت` | `wda.PORTRAIT` | ثابت |
| `ودا_بورتريت_وبسيديدون` | `wda.PORTRAIT_UPSIDEDOWN` | ثابت |
| `ودا_ديفيك_WAIT_مهلة` | `wda.DEVICE_WAIT_TIMEOUT` | ثابت |
| `ودا_رد_نداء_ERROR` | `wda.Callback.ERROR` | ثابت |
| `ودا_رد_نداء_HTTP_ريكويست_AFTER` | `wda.Callback.HTTP_REQUEST_AFTER` | ثابت |
| `ودا_رد_نداء_HTTP_ريكويست_قبل` | `wda.Callback.HTTP_REQUEST_BEFORE` | ثابت |
| `ودا_رد_نداء_RET_ABORT` | `wda.Callback.RET_ABORT` | ثابت |
| `ودا_رد_نداء_RET_RETRY` | `wda.Callback.RET_RETRY` | ثابت |
| `ودا_رد_نداء_RET_كونتينوي` | `wda.Callback.RET_CONTINUE` | ثابت |
| `ودا_ستاتوس_ERROR` | `wda.Status.ERROR` | ثابت |
| `ودا_ستاتوس_ونكنون` | `wda.Status.UNKNOWN` | ثابت |
| `ودا_لاندسكاب` | `wda.LANDSCAPE` | ثابت |
| `ودا_لاندسكاب_RIGHT` | `wda.LANDSCAPE_RIGHT` | ثابت |
| `ودا_وسبموكس_بيوسبموكس_موكس_كونيكتيون_وسبموكسد_PIPE` | `wda.usbmux.pyusbmux.MuxConnection.USBMUXD_PIPE` | ثابت |
