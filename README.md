Last updated: 2026-12-05

# مكتبة mygeotab للغة APL

مكتبة mygeotab للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mygeotab`.

## التثبيت

```
عمار مكتبة تحميل mygeotab
```

أو من داخل مشروعك:

```apl
استورد mygeotab
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mygeotab`، فلازم تكون متسطبة:

```
pip install mygeotab
```

## الكلمات اللي بتضيفها

**74 عنصراً عربياً** (الدوال: 69، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ميجيوتاب_ابي_API` | `mygeotab.api.API` | دالة |
| `ميجيوتاب_ابي_API_أضف` | `mygeotab.api.API.add` | دالة |
| `ميجيوتاب_ابي_API_احذف` | `mygeotab.api.API.remove` | دالة |
| `ميجيوتاب_ابي_API_استدعاء` | `mygeotab.api.API.call` | دالة |
| `ميجيوتاب_ابي_API_اوثينتيكات` | `mygeotab.api.API.authenticate` | دالة |
| `ميجيوتاب_ابي_API_جلب` | `mygeotab.api.API.get` | دالة |
| `ميجيوتاب_ابي_API_ضبط` | `mygeotab.api.API.set` | دالة |
| `ميجيوتاب_ابي_API_فروم_كريدينتيالس` | `mygeotab.api.API.from_credentials` | دالة |
| `ميجيوتاب_ابي_API_مولتي_استدعاء` | `mygeotab.api.API.multi_call` | دالة |
| `ميجيوتاب_ابي_اسينك_API` | `mygeotab.api_async.API` | دالة |
| `ميجيوتاب_ابي_اسينك_API_أضف_اسينك` | `mygeotab.api_async.API.add_async` | دالة |
| `ميجيوتاب_ابي_اسينك_API_احذف_اسينك` | `mygeotab.api_async.API.remove_async` | دالة |
| `ميجيوتاب_ابي_اسينك_API_استدعاء_اسينك` | `mygeotab.api_async.API.call_async` | دالة |
| `ميجيوتاب_ابي_اسينك_API_جلب_اسينك` | `mygeotab.api_async.API.get_async` | دالة |
| `ميجيوتاب_ابي_اسينك_API_ضبط_اسينك` | `mygeotab.api_async.API.set_async` | دالة |
| `ميجيوتاب_ابي_اسينك_API_فروم_كريدينتيالس` | `mygeotab.api_async.API.from_credentials` | دالة |
| `ميجيوتاب_ابي_اسينك_API_مولتي_استدعاء_اسينك` | `mygeotab.api_async.API.multi_call_async` | دالة |
| `ميجيوتاب_ابي_اسينك_سيرفير_استدعاء_اسينك` | `mygeotab.api_async.server_call_async` | دالة |
| `ميجيوتاب_ابي_جلب_ابي_ورل` | `mygeotab.api.get_api_url` | دالة |
| `ميجيوتاب_ابي_جلب_هيديرس` | `mygeotab.api.get_headers` | دالة |
| `ميجيوتاب_ابي_جيوتاب_HTTP_ادابتير` | `mygeotab.api.GeotabHTTPAdapter` | دالة |
| `ميجيوتاب_ابي_جيوتاب_HTTP_ادابتير_ينيت_بولماناجير` | `mygeotab.api.GeotabHTTPAdapter.init_poolmanager` | دالة |
| `ميجيوتاب_ابي_سيرفير_استدعاء` | `mygeotab.api.server_call` | دالة |
| `ميجيوتاب_ابي_كريدينتيالس` | `mygeotab.api.Credentials` | دالة |
| `ميجيوتاب_ابي_كريدينتيالس_جلب_بارام` | `mygeotab.api.Credentials.get_param` | دالة |
| `ميجيوتاب_التيتود_داس_ديفينيتيون_داس_جلب_جوب_ستاتوس_نتيجة` | `mygeotab.altitude.daas_definition.DaasGetJobStatusResult` | دالة |
| `ميجيوتاب_التيتود_داس_ديفينيتيون_داس_جلب_جوب_ستاتوس_نتيجة_يملك_فينيشيد` | `mygeotab.altitude.daas_definition.DaasGetJobStatusResult.has_finished` | دالة |
| `ميجيوتاب_التيتود_داس_ديفينيتيون_داس_جلب_كويري_نتيجة` | `mygeotab.altitude.daas_definition.DaasGetQueryResult` | دالة |
| `ميجيوتاب_التيتود_داس_ديفينيتيون_داس_خطأ` | `mygeotab.altitude.daas_definition.DaasError` | دالة |
| `ميجيوتاب_التيتود_داس_ديفينيتيون_داس_نتيجة` | `mygeotab.altitude.daas_definition.DaasResult` | دالة |
| `ميجيوتاب_التيتود_غلاف_التيتود_API` | `mygeotab.altitude.wrapper.AltitudeAPI` | دالة |
| `ميجيوتاب_التيتود_غلاف_التيتود_API_إنشاء_جوب` | `mygeotab.altitude.wrapper.AltitudeAPI.create_job` | دالة |
| `ميجيوتاب_التيتود_غلاف_التيتود_API_استدعاء_ابي` | `mygeotab.altitude.wrapper.AltitudeAPI.call_api` | دالة |
| `ميجيوتاب_التيتود_غلاف_التيتود_API_انتظار_فور_جوب_إلى_كومبليت` | `mygeotab.altitude.wrapper.AltitudeAPI.wait_for_job_to_complete` | دالة |
| `ميجيوتاب_التيتود_غلاف_التيتود_API_تشيك_جوب_ستاتوس` | `mygeotab.altitude.wrapper.AltitudeAPI.check_job_status` | دالة |
| `ميجيوتاب_التيتود_غلاف_التيتود_API_جلب_بيانات` | `mygeotab.altitude.wrapper.AltitudeAPI.get_data` | دالة |
| `ميجيوتاب_التيتود_غلاف_التيتود_API_دو` | `mygeotab.altitude.wrapper.AltitudeAPI.do` | دالة |
| `ميجيوتاب_التيتود_غلاف_التيتود_API_فيتش_بيانات` | `mygeotab.altitude.wrapper.AltitudeAPI.fetch_data` | دالة |
| `ميجيوتاب_باراميتيرس_كاميلكاسيفي_باراميتيرس` | `mygeotab.parameters.camelcaseify_parameters` | دالة |
| `ميجيوتاب_باراميتيرس_كونفيرت_جلب_باراميتيرس` | `mygeotab.parameters.convert_get_parameters` | دالة |
| `ميجيوتاب_داتيس_فورمات_يسو_تاريخ_ووقت` | `mygeotab.dates.format_iso_datetime` | دالة |
| `ميجيوتاب_داتيس_لوكاليز_تاريخ_ووقت` | `mygeotab.dates.localize_datetime` | دالة |
| `ميجيوتاب_سيرياليزيرس_جسون_ديسيرياليز` | `mygeotab.serializers.json_deserialize` | دالة |
| `ميجيوتاب_سيرياليزيرس_جسون_سيرياليز` | `mygeotab.serializers.json_serialize` | دالة |
| `ميجيوتاب_سيرياليزيرس_وبجيكت_ديسيرياليزير` | `mygeotab.serializers.object_deserializer` | دالة |
| `ميجيوتاب_سيرياليزيرس_وبجيكت_سيرياليزير` | `mygeotab.serializers.object_serializer` | دالة |
| `ميجيوتاب_كلي_سيسيون` | `mygeotab.cli.Session` | دالة |
| `ميجيوتاب_كلي_سيسيون_جلب_ابي` | `mygeotab.cli.Session.get_api` | دالة |
| `ميجيوتاب_كلي_سيسيون_جلب_سيسيونس` | `mygeotab.cli.Session.get_sessions` | دالة |
| `ميجيوتاب_كلي_سيسيون_حمّل` | `mygeotab.cli.Session.load` | دالة |
| `ميجيوتاب_كلي_سيسيون_ساف` | `mygeotab.cli.Session.save` | دالة |
| `ميجيوتاب_كلي_سيسيون_سيسيون_ناميس` | `mygeotab.cli.Session.session_names` | دالة |
| `ميجيوتاب_كلي_سيسيون_لوجاوت` | `mygeotab.cli.Session.logout` | دالة |
| `ميجيوتاب_كلي_سيسيون_لوجين` | `mygeotab.cli.Session.login` | دالة |
| `ميجيوتاب_كلي_قائمة_اكتيف_سيسيونس` | `mygeotab.cli.list_active_sessions` | دالة |
| `ميجيوتاب_كلي_لوجين` | `mygeotab.cli.login` | دالة |
| `ميجيوتاب_يكست_فيد_بيانات_فيد` | `mygeotab.ext.feed.DataFeed` | دالة |
| `ميجيوتاب_يكست_فيد_بيانات_فيد_بدء` | `mygeotab.ext.feed.DataFeed.start` | دالة |
| `ميجيوتاب_يكست_فيد_بيانات_فيد_ليستينير` | `mygeotab.ext.feed.DataFeedListener` | دالة |
| `ميجيوتاب_يكست_فيد_بيانات_فيد_ليستينير_عند_بيانات` | `mygeotab.ext.feed.DataFeedListener.on_data` | دالة |
| `ميجيوتاب_يكست_فيد_بيانات_فيد_ليستينير_عند_خطأ` | `mygeotab.ext.feed.DataFeedListener.on_error` | دالة |
| `ميجيوتاب_يكست_ينتيتيليست_API` | `mygeotab.ext.entitylist.API` | دالة |
| `ميجيوتاب_يكست_ينتيتيليست_API_جلب` | `mygeotab.ext.entitylist.API.get` | دالة |
| `ميجيوتاب_يكست_ينتيتيليست_ينتيتي_قائمة` | `mygeotab.ext.entitylist.EntityList` | دالة |
| `ميجيوتاب_يكست_ينتيتيليست_ينتيتي_قائمة_إلى_داتافرام` | `mygeotab.ext.entitylist.EntityList.to_dataframe` | دالة |
| `ميجيوتاب_يكست_ينتيتيليست_ينتيتي_قائمة_رتّب_حسب` | `mygeotab.ext.entitylist.EntityList.sort_by` | دالة |
| `ميجيوتاب_يكسيبتيونس_اوثينتيكاتيون_استثناء` | `mygeotab.exceptions.AuthenticationException` | دالة |
| `ميجيوتاب_يكسيبتيونس_مهلة_استثناء` | `mygeotab.exceptions.TimeoutException` | دالة |
| `ميجيوتاب_يكسيبتيونس_مي_جيوتاب_استثناء` | `mygeotab.exceptions.MyGeotabException` | دالة |
| `ميجيوتاب_ابي_اسينك_افتراضي_مهلة` | `mygeotab.api_async.DEFAULT_TIMEOUT` | ثابت |
| `ميجيوتاب_ابي_افتراضي_مهلة` | `mygeotab.api.DEFAULT_TIMEOUT` | ثابت |
| `ميجيوتاب_التيتود_غلاف_افتراضي_مهلة` | `mygeotab.altitude.wrapper.DEFAULT_TIMEOUT` | ثابت |
| `ميجيوتاب_التيتود_غلاف_التيتود_PROXY_سيرفير` | `mygeotab.altitude.wrapper.ALTITUDE_PROXY_SERVER` | ثابت |
| `ميجيوتاب_سيرياليزيرس_تاريخ_ووقت_MODE` | `mygeotab.serializers.DATETIME_MODE` | ثابت |
