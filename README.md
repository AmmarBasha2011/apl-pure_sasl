# مكتبة pure_sasl للغة APL

مكتبة puresasl للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `puresasl`.

## التثبيت

```
عمار مكتبة تحميل pure_sasl
```

أو من داخل مشروعك:

```apl
استورد puresasl
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `puresasl`، فلازم تكون متسطبة:

```
pip install pure-sasl
```

## الكلمات اللي بتضيفها

**51 عنصراً عربياً** (الدوال: 47، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بوريساسل_QOP` | `puresasl.QOP` | دالة |
| `بوريساسل_QOP_علم_فروم_اسم` | `puresasl.QOP.flag_from_name` | دالة |
| `بوريساسل_QOP_ناميس_فروم_بيتماسك` | `puresasl.QOP.names_from_bitmask` | دالة |
| `بوريساسل_SASL_بروتوكول_استثناء` | `puresasl.SASLProtocolException` | دالة |
| `بوريساسل_SASL_خطأ` | `puresasl.SASLError` | دالة |
| `بوريساسل_SASL_وارنينج` | `puresasl.SASLWarning` | دالة |
| `بوريساسل_كلينت_SASL_كلينت` | `puresasl.client.SASLClient` | دالة |
| `بوريساسل_كلينت_SASL_كلينت_بروسيس` | `puresasl.client.SASLClient.process` | دالة |
| `بوريساسل_كلينت_SASL_كلينت_تشوس_ميتشانيسم` | `puresasl.client.SASLClient.choose_mechanism` | دالة |
| `بوريساسل_كلينت_SASL_كلينت_ديسبوس` | `puresasl.client.SASLClient.dispose` | دالة |
| `بوريساسل_كلينت_SASL_كلينت_وراب` | `puresasl.client.SASLClient.wrap` | دالة |
| `بوريساسل_كلينت_SASL_كلينت_ونوراب` | `puresasl.client.SASLClient.unwrap` | دالة |
| `بوريساسل_ميتشانيسمس_إلى_بايتات` | `puresasl.mechanisms.to_bytes` | دالة |
| `بوريساسل_ميتشانيسمس_انونيماوس_ميتشانيسم` | `puresasl.mechanisms.AnonymousMechanism` | دالة |
| `بوريساسل_ميتشانيسمس_انونيماوس_ميتشانيسم_بروسيس` | `puresasl.mechanisms.AnonymousMechanism.process` | دالة |
| `بوريساسل_ميتشانيسمس_بلين_ميتشانيسم` | `puresasl.mechanisms.PlainMechanism` | دالة |
| `بوريساسل_ميتشانيسمس_بلين_ميتشانيسم_بروسيس` | `puresasl.mechanisms.PlainMechanism.process` | دالة |
| `بوريساسل_ميتشانيسمس_بلين_ميتشانيسم_ديسبوس` | `puresasl.mechanisms.PlainMechanism.dispose` | دالة |
| `بوريساسل_ميتشانيسمس_بلين_ميتشانيسم_وراب` | `puresasl.mechanisms.PlainMechanism.wrap` | دالة |
| `بوريساسل_ميتشانيسمس_بلين_ميتشانيسم_ونوراب` | `puresasl.mechanisms.PlainMechanism.unwrap` | دالة |
| `بوريساسل_ميتشانيسمس_جسابي_ميتشانيسم` | `puresasl.mechanisms.GSSAPIMechanism` | دالة |
| `بوريساسل_ميتشانيسمس_جسابي_ميتشانيسم_بروسيس` | `puresasl.mechanisms.GSSAPIMechanism.process` | دالة |
| `بوريساسل_ميتشانيسمس_جسابي_ميتشانيسم_ديسبوس` | `puresasl.mechanisms.GSSAPIMechanism.dispose` | دالة |
| `بوريساسل_ميتشانيسمس_جسابي_ميتشانيسم_وراب` | `puresasl.mechanisms.GSSAPIMechanism.wrap` | دالة |
| `بوريساسل_ميتشانيسمس_جسابي_ميتشانيسم_ونوراب` | `puresasl.mechanisms.GSSAPIMechanism.unwrap` | دالة |
| `بوريساسل_ميتشانيسمس_ديجيست_MD_5_ميتشانيسم` | `puresasl.mechanisms.DigestMD5Mechanism` | دالة |
| `بوريساسل_ميتشانيسمس_ديجيست_MD_5_ميتشانيسم_اوثينتيكات_سيرفير` | `puresasl.mechanisms.DigestMD5Mechanism.authenticate_server` | دالة |
| `بوريساسل_ميتشانيسمس_ديجيست_MD_5_ميتشانيسم_بارس_تشالينج` | `puresasl.mechanisms.DigestMD5Mechanism.parse_challenge` | دالة |
| `بوريساسل_ميتشانيسمس_ديجيست_MD_5_ميتشانيسم_بروسيس` | `puresasl.mechanisms.DigestMD5Mechanism.process` | دالة |
| `بوريساسل_ميتشانيسمس_ديجيست_MD_5_ميتشانيسم_جين_هاش` | `puresasl.mechanisms.DigestMD5Mechanism.gen_hash` | دالة |
| `بوريساسل_ميتشانيسمس_ديجيست_MD_5_ميتشانيسم_ديسبوس` | `puresasl.mechanisms.DigestMD5Mechanism.dispose` | دالة |
| `بوريساسل_ميتشانيسمس_ديجيست_MD_5_ميتشانيسم_ريسبونس` | `puresasl.mechanisms.DigestMD5Mechanism.response` | دالة |
| `بوريساسل_ميتشانيسمس_ديجيست_MD_5_ميتشانيسم_وراب` | `puresasl.mechanisms.DigestMD5Mechanism.wrap` | دالة |
| `بوريساسل_ميتشانيسمس_ديجيست_MD_5_ميتشانيسم_ونوراب` | `puresasl.mechanisms.DigestMD5Mechanism.unwrap` | دالة |
| `بوريساسل_ميتشانيسمس_كرام_MD_5_ميتشانيسم` | `puresasl.mechanisms.CramMD5Mechanism` | دالة |
| `بوريساسل_ميتشانيسمس_كرام_MD_5_ميتشانيسم_بروسيس` | `puresasl.mechanisms.CramMD5Mechanism.process` | دالة |
| `بوريساسل_ميتشانيسمس_كرام_MD_5_ميتشانيسم_ديسبوس` | `puresasl.mechanisms.CramMD5Mechanism.dispose` | دالة |
| `بوريساسل_ميتشانيسمس_كوت` | `puresasl.mechanisms.quote` | دالة |
| `بوريساسل_ميتشانيسمس_ميتشانيسم` | `puresasl.mechanisms.Mechanism` | دالة |
| `بوريساسل_ميتشانيسمس_ميتشانيسم_بروسيس` | `puresasl.mechanisms.Mechanism.process` | دالة |
| `بوريساسل_ميتشانيسمس_ميتشانيسم_ديسبوس` | `puresasl.mechanisms.Mechanism.dispose` | دالة |
| `بوريساسل_ميتشانيسمس_ميتشانيسم_وراب` | `puresasl.mechanisms.Mechanism.wrap` | دالة |
| `بوريساسل_ميتشانيسمس_ميتشانيسم_ونوراب` | `puresasl.mechanisms.Mechanism.unwrap` | دالة |
| `بوريساسل_ميتشانيسمس_يكستيرنال_ميتشانيسم` | `puresasl.mechanisms.ExternalMechanism` | دالة |
| `بوريساسل_ميتشانيسمس_يكستيرنال_ميتشانيسم_بروسيس` | `puresasl.mechanisms.ExternalMechanism.process` | دالة |
| `بوريساسل_ميتشانيسمس_يكستيرنال_ميتشانيسم_وراب` | `puresasl.mechanisms.ExternalMechanism.wrap` | دالة |
| `بوريساسل_ميتشانيسمس_يكستيرنال_ميتشانيسم_ونوراب` | `puresasl.mechanisms.ExternalMechanism.unwrap` | دالة |
| `بوريساسل_QOP_AUTH` | `puresasl.QOP.AUTH` | ثابت |
| `بوريساسل_QOP_AUTH_CONF` | `puresasl.QOP.AUTH_CONF` | ثابت |
| `بوريساسل_QOP_AUTH_INT` | `puresasl.QOP.AUTH_INT` | ثابت |
| `بوريساسل_ميتشانيسمس_PY3` | `puresasl.mechanisms.PY3` | ثابت |
