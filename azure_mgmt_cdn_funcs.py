"""مولّد تلقائياً — مكتبة azure_mgmt_cdn لـ APL.

شبكة توصيل المحتوى.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية azure.mgmt.cdn، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AZURE_MGMT_CDN_FUNCS = {
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_AFD_حالة_بروبيرتيس": "azure.mgmt.cdn.types.AFDStateProperties",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_AFD_دومين": "azure.mgmt.cdn.types.AFDDomain",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_AFD_دومين_بروبيرتيس": "azure.mgmt.cdn.types.AFDDomainProperties",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_AFD_دومين_حدّث_باراميتيرس": "azure.mgmt.cdn.types.AFDDomainUpdateParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_AFD_دومين_حدّث_بروبيرتيس_باراميتيرس": "azure.mgmt.cdn.types.AFDDomainUpdatePropertiesParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_AFD_دومين_هتبس_باراميتيرس": "azure.mgmt.cdn.types.AFDDomainHttpsParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_AFD_دومين_هتبس_كوستوميزيد_سيفير_سويت_ضبط": "azure.mgmt.cdn.types.AFDDomainHttpsCustomizedCipherSuiteSet",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_AFD_وريجين": "azure.mgmt.cdn.types.AFDOrigin",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_AFD_وريجين_بروبيرتيس": "azure.mgmt.cdn.types.AFDOriginProperties",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_AFD_وريجين_جمّع": "azure.mgmt.cdn.types.AFDOriginGroup",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_AFD_وريجين_جمّع_بروبيرتيس": "azure.mgmt.cdn.types.AFDOriginGroupProperties",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_AFD_وريجين_جمّع_حدّث_باراميتيرس": "azure.mgmt.cdn.types.AFDOriginGroupUpdateParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_AFD_وريجين_جمّع_حدّث_بروبيرتيس_باراميتيرس": "azure.mgmt.cdn.types.AFDOriginGroupUpdatePropertiesParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_AFD_وريجين_حدّث_باراميتيرس": "azure.mgmt.cdn.types.AFDOriginUpdateParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_AFD_وريجين_حدّث_بروبيرتيس_باراميتيرس": "azure.mgmt.cdn.types.AFDOriginUpdatePropertiesParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_AFD_يندبوينت": "azure.mgmt.cdn.types.AFDEndpoint",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_AFD_يندبوينت_بروبيرتيس": "azure.mgmt.cdn.types.AFDEndpointProperties",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_AFD_يندبوينت_بروبيرتيس_حدّث_باراميتيرس": "azure.mgmt.cdn.types.AFDEndpointPropertiesUpdateParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_AFD_يندبوينت_حدّث_باراميتيرس": "azure.mgmt.cdn.types.AFDEndpointUpdateParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ازور_أول_بارتي_ماناجيد_سيرتيفيكات_باراميتيرس": "azure.mgmt.cdn.types.AzureFirstPartyManagedCertificateParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_افد_بورج_باراميتيرس": "azure.mgmt.cdn.types.AfdPurgeParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_افد_راوت_ذاكرة_مؤقتة_كونفيجوراتيون": "azure.mgmt.cdn.types.AfdRouteCacheConfiguration",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_افد_سيكريت_متلس_سيرتيفيكات_سلسلة": "azure.mgmt.cdn.types.AfdSecretMtlsCertificateChain",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_اكتيفاتيد_ريساورك_ريفيرينك": "azure.mgmt.cdn.types.ActivatedResourceReference",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_باتش_رول_بروبيرتيس": "azure.mgmt.cdn.types.BatchRuleProperties",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_بروفيل": "azure.mgmt.cdn.types.Profile",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_بروفيل_بروبيرتيس": "azure.mgmt.cdn.types.ProfileProperties",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_بروفيل_بروبيرتيس_حدّث_باراميتيرس": "azure.mgmt.cdn.types.ProfilePropertiesUpdateParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_بروفيل_تشانج_سكو_واف_مابينج": "azure.mgmt.cdn.types.ProfileChangeSkuWafMapping",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_بروفيل_حدّث_باراميتيرس": "azure.mgmt.cdn.types.ProfileUpdateParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_بروفيل_سجل_سكروبينج": "azure.mgmt.cdn.types.ProfileLogScrubbing",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_بروفيل_سكروبينج_روليس": "azure.mgmt.cdn.types.ProfileScrubbingRules",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_بروفيل_وبجراد_باراميتيرس": "azure.mgmt.cdn.types.ProfileUpgradeParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_بروكسي_ريساورك": "azure.mgmt.cdn.types.ProxyResource",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_بورج_باراميتيرس": "azure.mgmt.cdn.types.PurgeParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_بوست_ارجس_طابق_شرط_باراميتيرس": "azure.mgmt.cdn.types.PostArgsMatchConditionParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_بوليسي_سيتينجس": "azure.mgmt.cdn.types.PolicySettings",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_تراكيد_ريساورك": "azure.mgmt.cdn.types.TrackedResource",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_تشيك_اسم_افيلابيليتي_ينبوت": "azure.mgmt.cdn.types.CheckNameAvailabilityInput",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_تشيك_هوست_اسم_افيلابيليتي_ينبوت": "azure.mgmt.cdn.types.CheckHostNameAvailabilityInput",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_تشيك_يندبوينت_اسم_افيلابيليتي_ينبوت": "azure.mgmt.cdn.types.CheckEndpointNameAvailabilityInput",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_جيو_صفّي": "azure.mgmt.cdn.types.GeoFilter",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_حمّل_باراميتيرس": "azure.mgmt.cdn.types.LoadParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_حمّل_بالانسينج_سيتينجس_باراميتيرس": "azure.mgmt.cdn.types.LoadBalancingSettingsParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_دومين_فاليداتيون_بروبيرتيس": "azure.mgmt.cdn.types.DomainValidationProperties",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ديب_كريتيد_كوستوم_دومين": "azure.mgmt.cdn.types.DeepCreatedCustomDomain",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ديب_كريتيد_كوستوم_دومين_بروبيرتيس": "azure.mgmt.cdn.types.DeepCreatedCustomDomainProperties",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ديب_كريتيد_وريجين": "azure.mgmt.cdn.types.DeepCreatedOrigin",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ديب_كريتيد_وريجين_بروبيرتيس": "azure.mgmt.cdn.types.DeepCreatedOriginProperties",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ديب_كريتيد_وريجين_جمّع": "azure.mgmt.cdn.types.DeepCreatedOriginGroup",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ديب_كريتيد_وريجين_جمّع_بروبيرتيس": "azure.mgmt.cdn.types.DeepCreatedOriginGroupProperties",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ديليفيري_رول": "azure.mgmt.cdn.types.DeliveryRule",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ديليفيري_رول_بوست_ارجس_شرط": "azure.mgmt.cdn.types.DeliveryRulePostArgsCondition",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ديليفيري_رول_ذاكرة_مؤقتة_مفتاح_كويري_نص_اكتيون": "azure.mgmt.cdn.types.DeliveryRuleCacheKeyQueryStringAction",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ديليفيري_رول_ذاكرة_مؤقتة_يكسبيراتيون_اكتيون": "azure.mgmt.cdn.types.DeliveryRuleCacheExpirationAction",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ديليفيري_رول_راوت_كونفيجوراتيون_وفيريد_اكتيون": "azure.mgmt.cdn.types.DeliveryRuleRouteConfigurationOverrideAction",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ديليفيري_رول_ريسبونس_هيدير_اكتيون": "azure.mgmt.cdn.types.DeliveryRuleResponseHeaderAction",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ديليفيري_رول_ريكويست_بودي_شرط": "azure.mgmt.cdn.types.DeliveryRuleRequestBodyCondition",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ديليفيري_رول_ريكويست_ستشيم_شرط": "azure.mgmt.cdn.types.DeliveryRuleRequestSchemeCondition",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ديليفيري_رول_ريكويست_ميثود_شرط": "azure.mgmt.cdn.types.DeliveryRuleRequestMethodCondition",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ديليفيري_رول_ريكويست_هيدير_اكتيون": "azure.mgmt.cdn.types.DeliveryRuleRequestHeaderAction",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ديليفيري_رول_ريكويست_هيدير_شرط": "azure.mgmt.cdn.types.DeliveryRuleRequestHeaderCondition",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ديليفيري_رول_ريكويست_وري_شرط": "azure.mgmt.cdn.types.DeliveryRuleRequestUriCondition",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ديليفيري_رول_ريموت_ادريس_شرط": "azure.mgmt.cdn.types.DeliveryRuleRemoteAddressCondition",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ديليفيري_رول_سل_بروتوكول_شرط": "azure.mgmt.cdn.types.DeliveryRuleSslProtocolCondition",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ديليفيري_رول_سوكيت_ادر_شرط": "azure.mgmt.cdn.types.DeliveryRuleSocketAddrCondition",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ديليفيري_رول_سيرفير_بورت_شرط": "azure.mgmt.cdn.types.DeliveryRuleServerPortCondition",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ديليفيري_رول_كلينت_بورت_شرط": "azure.mgmt.cdn.types.DeliveryRuleClientPortCondition",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ديليفيري_رول_كوكيس_شرط": "azure.mgmt.cdn.types.DeliveryRuleCookiesCondition",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ديليفيري_رول_كويري_نص_شرط": "azure.mgmt.cdn.types.DeliveryRuleQueryStringCondition",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ديليفيري_رول_هتب_فيرسيون_شرط": "azure.mgmt.cdn.types.DeliveryRuleHttpVersionCondition",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ديليفيري_رول_هل_ديفيك_شرط": "azure.mgmt.cdn.types.DeliveryRuleIsDeviceCondition",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ديليفيري_رول_هوست_اسم_شرط": "azure.mgmt.cdn.types.DeliveryRuleHostNameCondition",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ديليفيري_رول_ورل_مسار_شرط": "azure.mgmt.cdn.types.DeliveryRuleUrlPathCondition",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ديليفيري_رول_ورل_ملف_اسم_شرط": "azure.mgmt.cdn.types.DeliveryRuleUrlFileNameCondition",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ديليفيري_رول_ورل_ملف_يكستينسيون_شرط": "azure.mgmt.cdn.types.DeliveryRuleUrlFileExtensionCondition",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ديليفيري_رول_يدج_اكتيون_باراميتيرس": "azure.mgmt.cdn.types.DeliveryRuleEdgeActionParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ذاكرة_مؤقتة_كونفيجوراتيون": "azure.mgmt.cdn.types.CacheConfiguration",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ذاكرة_مؤقتة_مفتاح_كويري_نص_اكتيون_باراميتيرس": "azure.mgmt.cdn.types.CacheKeyQueryStringActionParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ذاكرة_مؤقتة_يكسبيراتيون_اكتيون_باراميتيرس": "azure.mgmt.cdn.types.CacheExpirationActionParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_راوت": "azure.mgmt.cdn.types.Route",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_راوت_بروبيرتيس": "azure.mgmt.cdn.types.RouteProperties",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_راوت_حدّث_باراميتيرس": "azure.mgmt.cdn.types.RouteUpdateParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_راوت_حدّث_بروبيرتيس_باراميتيرس": "azure.mgmt.cdn.types.RouteUpdatePropertiesParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_راوت_كونفيجوراتيون_وفيريد_اكتيون_باراميتيرس": "azure.mgmt.cdn.types.RouteConfigurationOverrideActionParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_رول": "azure.mgmt.cdn.types.Rule",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_رول_بروبيرتيس": "azure.mgmt.cdn.types.RuleProperties",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_رول_حدّث_باراميتيرس": "azure.mgmt.cdn.types.RuleUpdateParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_رول_حدّث_بروبيرتيس_باراميتيرس": "azure.mgmt.cdn.types.RuleUpdatePropertiesParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_رول_ضبط": "azure.mgmt.cdn.types.RuleSet",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_رول_ضبط_بروبيرتيس": "azure.mgmt.cdn.types.RuleSetProperties",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ريساورك": "azure.mgmt.cdn.types.Resource",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ريساورك_ريفيرينك": "azure.mgmt.cdn.types.ResourceReference",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ريسبونس_باسيد_وريجين_خطأ_ديتيكتيون_باراميتيرس": "azure.mgmt.cdn.types.ResponseBasedOriginErrorDetectionParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ريكويست_بودي_طابق_شرط_باراميتيرس": "azure.mgmt.cdn.types.RequestBodyMatchConditionParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ريكويست_ستشيم_طابق_شرط_باراميتيرس": "azure.mgmt.cdn.types.RequestSchemeMatchConditionParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ريكويست_ميثود_طابق_شرط_باراميتيرس": "azure.mgmt.cdn.types.RequestMethodMatchConditionParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ريكويست_هيدير_طابق_شرط_باراميتيرس": "azure.mgmt.cdn.types.RequestHeaderMatchConditionParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ريكويست_وري_طابق_شرط_باراميتيرس": "azure.mgmt.cdn.types.RequestUriMatchConditionParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ريموت_ادريس_طابق_شرط_باراميتيرس": "azure.mgmt.cdn.types.RemoteAddressMatchConditionParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_سكو": "azure.mgmt.cdn.types.Sku",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_سل_بروتوكول_طابق_شرط_باراميتيرس": "azure.mgmt.cdn.types.SslProtocolMatchConditionParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_سوكيت_ادر_طابق_شرط_باراميتيرس": "azure.mgmt.cdn.types.SocketAddrMatchConditionParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_سيرفير_بورت_طابق_شرط_باراميتيرس": "azure.mgmt.cdn.types.ServerPortMatchConditionParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_سيستيم_بيانات": "azure.mgmt.cdn.types.SystemData",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_سيكريت": "azure.mgmt.cdn.types.Secret",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_سيكريت_بروبيرتيس": "azure.mgmt.cdn.types.SecretProperties",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_سيكوريتي_بوليسي": "azure.mgmt.cdn.types.SecurityPolicy",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_سيكوريتي_بوليسي_بروبيرتيس": "azure.mgmt.cdn.types.SecurityPolicyProperties",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_سيكوريتي_بوليسي_حدّث_باراميتيرس": "azure.mgmt.cdn.types.SecurityPolicyUpdateParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_سيكوريتي_بوليسي_حدّث_بروبيرتيس": "azure.mgmt.cdn.types.SecurityPolicyUpdateProperties",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_سيكوريتي_بوليسي_ويب_ابليكاتيون_فيريوال_اسوسياتيون": "azure.mgmt.cdn.types.SecurityPolicyWebApplicationFirewallAssociation",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_سيكوريتي_بوليسي_ويب_ابليكاتيون_فيريوال_باراميتيرس": "azure.mgmt.cdn.types.SecurityPolicyWebApplicationFirewallParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_شاريد_بريفات_لينك_ريساورك_بروبيرتيس": "azure.mgmt.cdn.types.SharedPrivateLinkResourceProperties",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_طابق_شرط": "azure.mgmt.cdn.types.MatchCondition",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_فاليدات_بروب_ينبوت": "azure.mgmt.cdn.types.ValidateProbeInput",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_فاليدات_سيكريت_ينبوت": "azure.mgmt.cdn.types.ValidateSecretInput",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_فاليدات_كوستوم_دومين_ينبوت": "azure.mgmt.cdn.types.ValidateCustomDomainInput",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_كان_ميجرات_باراميتيرس": "azure.mgmt.cdn.types.CanMigrateParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_كدن_سيرتيفيكات_ساورك_باراميتيرس": "azure.mgmt.cdn.types.CdnCertificateSourceParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_كدن_ماناجيد_هتبس_باراميتيرس": "azure.mgmt.cdn.types.CdnManagedHttpsParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_كدن_ميجراتيون_إلى_افد_باراميتيرس": "azure.mgmt.cdn.types.CdnMigrationToAfdParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_كدن_ويب_ابليكاتيون_فيريوال_بوليسي": "azure.mgmt.cdn.types.CdnWebApplicationFirewallPolicy",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_كدن_ويب_ابليكاتيون_فيريوال_بوليسي_باتش_باراميتيرس": "azure.mgmt.cdn.types.CdnWebApplicationFirewallPolicyPatchParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_كدن_ويب_ابليكاتيون_فيريوال_بوليسي_بروبيرتيس": "azure.mgmt.cdn.types.CdnWebApplicationFirewallPolicyProperties",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_كدن_يندبوينت": "azure.mgmt.cdn.types.CdnEndpoint",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_كلينت_بورت_طابق_شرط_باراميتيرس": "azure.mgmt.cdn.types.ClientPortMatchConditionParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_كلينت_سيرتيفيكات_ريكويريد_اند_فاليداتيد_ادفانسيد_سيتينجس": "azure.mgmt.cdn.types.ClientCertificateRequiredAndValidatedAdvancedSettings",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_كلينت_سيرتيفيكات_ريكويريد_اند_وريجين_فاليداتيس_ادفانسيد_سيتينجس": "azure.mgmt.cdn.types.ClientCertificateRequiredAndOriginValidatesAdvancedSettings",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_كلينت_سيرتيفيكات_فاليداتيد_يف_بريسينتيد_ادفانسيد_سيتينجس": "azure.mgmt.cdn.types.ClientCertificateValidatedIfPresentedAdvancedSettings",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_كوستوم_دومين_باراميتيرس": "azure.mgmt.cdn.types.CustomDomainParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_كوستوم_دومين_بروبيرتيس_باراميتيرس": "azure.mgmt.cdn.types.CustomDomainPropertiesParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_كوستوم_رول": "azure.mgmt.cdn.types.CustomRule",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_كوستوم_رول_قائمة": "azure.mgmt.cdn.types.CustomRuleList",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_كوستومير_سيرتيفيكات_باراميتيرس": "azure.mgmt.cdn.types.CustomerCertificateParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_كوكيس_طابق_شرط_باراميتيرس": "azure.mgmt.cdn.types.CookiesMatchConditionParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_كومبريسيون_سيتينجس": "azure.mgmt.cdn.types.CompressionSettings",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_كومبليت_متلس_باسثراوغ_إلى_وريجين_ادفانسيد_سيتينجس": "azure.mgmt.cdn.types.CompleteMtlsPassthroughToOriginAdvancedSettings",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_كويري_نص_طابق_شرط_باراميتيرس": "azure.mgmt.cdn.types.QueryStringMatchConditionParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ماناجيد_رول_جمّع_وفيريد": "azure.mgmt.cdn.types.ManagedRuleGroupOverride",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ماناجيد_رول_ضبط": "azure.mgmt.cdn.types.ManagedRuleSet",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ماناجيد_رول_ضبط_قائمة": "azure.mgmt.cdn.types.ManagedRuleSetList",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ماناجيد_رول_وفيريد": "azure.mgmt.cdn.types.ManagedRuleOverride",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ماناجيد_سيرتيفيكات_باراميتيرس": "azure.mgmt.cdn.types.ManagedCertificateParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ماناجيد_سيرفيك_يدينتيتي": "azure.mgmt.cdn.types.ManagedServiceIdentity",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_معدل_حد_رول": "azure.mgmt.cdn.types.RateLimitRule",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_معدل_حد_رول_قائمة": "azure.mgmt.cdn.types.RateLimitRuleList",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_مفتاح_فاولت_سيجنينج_مفتاح_باراميتيرس": "azure.mgmt.cdn.types.KeyVaultSigningKeyParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_مفتاح_فاولت_سيرتيفيكات_ساورك_باراميتيرس": "azure.mgmt.cdn.types.KeyVaultCertificateSourceParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ميجراتيون_باراميتيرس": "azure.mgmt.cdn.types.MigrationParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ميجراتيون_ويب_ابليكاتيون_فيريوال_مابينج": "azure.mgmt.cdn.types.MigrationWebApplicationFirewallMapping",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ميجراتيون_يندبوينت_مابينج": "azure.mgmt.cdn.types.MigrationEndpointMapping",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_هتب_خطأ_مدى_باراميتيرس": "azure.mgmt.cdn.types.HttpErrorRangeParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_هتب_فيرسيون_طابق_شرط_باراميتيرس": "azure.mgmt.cdn.types.HttpVersionMatchConditionParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_هل_ديفيك_طابق_شرط_باراميتيرس": "azure.mgmt.cdn.types.IsDeviceMatchConditionParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_هوست_اسم_طابق_شرط_باراميتيرس": "azure.mgmt.cdn.types.HostNameMatchConditionParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_هيدير_اكتيون_باراميتيرس": "azure.mgmt.cdn.types.HeaderActionParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_هيلث_بروب_باراميتيرس": "azure.mgmt.cdn.types.HealthProbeParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ورل_ريديريكت_اكتيون": "azure.mgmt.cdn.types.UrlRedirectAction",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ورل_ريديريكت_اكتيون_باراميتيرس": "azure.mgmt.cdn.types.UrlRedirectActionParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ورل_ريوريت_اكتيون": "azure.mgmt.cdn.types.UrlRewriteAction",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ورل_ريوريت_اكتيون_باراميتيرس": "azure.mgmt.cdn.types.UrlRewriteActionParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ورل_سيجنينج_اكتيون": "azure.mgmt.cdn.types.UrlSigningAction",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ورل_سيجنينج_اكتيون_باراميتيرس": "azure.mgmt.cdn.types.UrlSigningActionParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ورل_سيجنينج_بارام_يدينتيفير": "azure.mgmt.cdn.types.UrlSigningParamIdentifier",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ورل_سيجنينج_مفتاح": "azure.mgmt.cdn.types.UrlSigningKey",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ورل_سيجنينج_مفتاح_باراميتيرس": "azure.mgmt.cdn.types.UrlSigningKeyParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ورل_مسار_طابق_شرط_باراميتيرس": "azure.mgmt.cdn.types.UrlPathMatchConditionParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ورل_ملف_اسم_طابق_شرط_باراميتيرس": "azure.mgmt.cdn.types.UrlFileNameMatchConditionParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_ورل_ملف_يكستينسيون_طابق_شرط_باراميتيرس": "azure.mgmt.cdn.types.UrlFileExtensionMatchConditionParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_وريجين": "azure.mgmt.cdn.types.Origin",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_وريجين_اوثينتيكاتيون_بروبيرتيس": "azure.mgmt.cdn.types.OriginAuthenticationProperties",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_وريجين_بروبيرتيس": "azure.mgmt.cdn.types.OriginProperties",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_وريجين_جمّع": "azure.mgmt.cdn.types.OriginGroup",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_وريجين_جمّع_بروبيرتيس": "azure.mgmt.cdn.types.OriginGroupProperties",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_وريجين_جمّع_حدّث_باراميتيرس": "azure.mgmt.cdn.types.OriginGroupUpdateParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_وريجين_جمّع_حدّث_بروبيرتيس_باراميتيرس": "azure.mgmt.cdn.types.OriginGroupUpdatePropertiesParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_وريجين_جمّع_وفيريد": "azure.mgmt.cdn.types.OriginGroupOverride",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_وريجين_جمّع_وفيريد_اكتيون": "azure.mgmt.cdn.types.OriginGroupOverrideAction",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_وريجين_جمّع_وفيريد_اكتيون_باراميتيرس": "azure.mgmt.cdn.types.OriginGroupOverrideActionParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_وريجين_حدّث_باراميتيرس": "azure.mgmt.cdn.types.OriginUpdateParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_وريجين_حدّث_بروبيرتيس_باراميتيرس": "azure.mgmt.cdn.types.OriginUpdatePropertiesParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_وسير_اسيجنيد_يدينتيتي": "azure.mgmt.cdn.types.UserAssignedIdentity",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_وسير_ماناجيد_هتبس_باراميتيرس": "azure.mgmt.cdn.types.UserManagedHttpsParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_يدج_اكتيون": "azure.mgmt.cdn.types.EdgeAction",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_يندبوينت": "azure.mgmt.cdn.types.Endpoint",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_يندبوينت_بروبيرتيس": "azure.mgmt.cdn.types.EndpointProperties",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_يندبوينت_بروبيرتيس_حدّث_باراميتيرس": "azure.mgmt.cdn.types.EndpointPropertiesUpdateParameters",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_يندبوينت_بروبيرتيس_حدّث_باراميتيرس_ديليفيري_بوليسي": "azure.mgmt.cdn.types.EndpointPropertiesUpdateParametersDeliveryPolicy",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_يندبوينت_بروبيرتيس_حدّث_باراميتيرس_ويب_ابليكاتيون_فيريوال_بوليسي_لينك": "azure.mgmt.cdn.types.EndpointPropertiesUpdateParametersWebApplicationFirewallPolicyLink",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_يندبوينت_حدّث_باراميتيرس": "azure.mgmt.cdn.types.EndpointUpdateParameters",
}

AZURE_MGMT_CDN_CONSTS = {
    "أزور_سي_دي_إن_مجمت_كدن_TYPE_تشيكينج": "azure.mgmt.cdn.TYPE_CHECKING",
    "أزور_سي_دي_إن_مجمت_كدن_أنواع_TYPE_تشيكينج": "azure.mgmt.cdn.types.TYPE_CHECKING",
    "أزور_سي_دي_إن_مجمت_كدن_فيرسيون": "azure.mgmt.cdn.VERSION",
    "أزور_سي_دي_إن_مجمت_كدن_موديلس_TYPE_تشيكينج": "azure.mgmt.cdn.models.TYPE_CHECKING",
    "أزور_سي_دي_إن_مجمت_كدن_وبيراتيونس_TYPE_تشيكينج": "azure.mgmt.cdn.operations.TYPE_CHECKING",
    "أزور_سي_دي_إن_مجمت_كدن_يو_TYPE_تشيكينج": "azure.mgmt.cdn.aio.TYPE_CHECKING",
    "أزور_سي_دي_إن_مجمت_كدن_يو_وبيراتيونس_TYPE_تشيكينج": "azure.mgmt.cdn.aio.operations.TYPE_CHECKING",
}

IMPORT_MODULES = ['azure.mgmt.cdn', 'azure.mgmt.cdn.aio', 'azure.mgmt.cdn.aio.operations', 'azure.mgmt.cdn.models', 'azure.mgmt.cdn.operations', 'azure.mgmt.cdn.types']
IMPORT_CHECK = r"(?<![\w.])(?:azure.mgmt.cdn)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AZURE_MGMT_CDN_HELP = [
    "# azure_mgmt_cdn - شبكة توصيل المحتوى",
]

_AZURE_MGMT_CDN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _azure_mgmt_cdn_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AZURE_MGMT_CDN_CONSTS:
        return AZURE_MGMT_CDN_CONSTS[word]
    if word in AZURE_MGMT_CDN_FUNCS:
        return AZURE_MGMT_CDN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AZURE_MGMT_CDN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AZURE_MGMT_CDN_TOKEN.sub(_azure_mgmt_cdn_replace, text)
