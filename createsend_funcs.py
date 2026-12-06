"""مولّد تلقائياً — مكتبة createsend لـ APL.

مكتبة createsend للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية createsend، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CREATESEND_FUNCS = {
    "كريتيسيند_ادمينيستراتور_ادمينيستراتور": "createsend.administrator.Administrator",
    "كريتيسيند_ادمينيستراتور_ادمينيستراتور_أضف": "createsend.administrator.Administrator.add",
    "كريتيسيند_ادمينيستراتور_ادمينيستراتور_احذف": "createsend.administrator.Administrator.delete",
    "كريتيسيند_ادمينيستراتور_ادمينيستراتور_جلب": "createsend.administrator.Administrator.get",
    "كريتيسيند_ادمينيستراتور_ادمينيستراتور_حدّث": "createsend.administrator.Administrator.update",
    "كريتيسيند_بيرسون_بيرسون": "createsend.person.Person",
    "كريتيسيند_بيرسون_بيرسون_أضف": "createsend.person.Person.add",
    "كريتيسيند_بيرسون_بيرسون_احذف": "createsend.person.Person.delete",
    "كريتيسيند_بيرسون_بيرسون_جلب": "createsend.person.Person.get",
    "كريتيسيند_بيرسون_بيرسون_حدّث": "createsend.person.Person.update",
    "كريتيسيند_ترانساكتيونال_ترانساكتيونال": "createsend.transactional.Transactional",
    "كريتيسيند_ترانساكتيونال_ترانساكتيونال_إحصاءات": "createsend.transactional.Transactional.statistics",
    "كريتيسيند_ترانساكتيونال_ترانساكتيونال_سمارت_يميل_ديتيلس": "createsend.transactional.Transactional.smart_email_details",
    "كريتيسيند_ترانساكتيونال_ترانساكتيونال_سمارت_يميل_سيند": "createsend.transactional.Transactional.smart_email_send",
    "كريتيسيند_ترانساكتيونال_ترانساكتيونال_سمارت_يميل_قائمة": "createsend.transactional.Transactional.smart_email_list",
    "كريتيسيند_ترانساكتيونال_ترانساكتيونال_كلاسيك_يميل_جراوبس": "createsend.transactional.Transactional.classic_email_groups",
    "كريتيسيند_ترانساكتيونال_ترانساكتيونال_كلاسيك_يميل_سيند": "createsend.transactional.Transactional.classic_email_send",
    "كريتيسيند_ترانساكتيونال_ترانساكتيونال_ميساج_تيميلين": "createsend.transactional.Transactional.message_timeline",
    "كريتيسيند_ترانساكتيونال_ترانساكتيونال_ميساج_ديتيلس": "createsend.transactional.Transactional.message_details",
    "كريتيسيند_ترانساكتيونال_ترانساكتيونال_ميساج_ريسيند": "createsend.transactional.Transactional.message_resend",
    "كريتيسيند_تيمبلات_تيمبلات": "createsend.template.Template",
    "كريتيسيند_تيمبلات_تيمبلات_إنشاء": "createsend.template.Template.create",
    "كريتيسيند_تيمبلات_تيمبلات_احذف": "createsend.template.Template.delete",
    "كريتيسيند_تيمبلات_تيمبلات_حدّث": "createsend.template.Template.update",
    "كريتيسيند_تيمبلات_تيمبلات_ديتيلس": "createsend.template.Template.details",
    "كريتيسيند_جاورني_جاورني": "createsend.journey.Journey",
    "كريتيسيند_جاورني_جاورني_سوماري": "createsend.journey.Journey.summary",
    "كريتيسيند_جاورني_يميل_جاورني_يميل": "createsend.journey_email.JourneyEmail",
    "كريتيسيند_جاورني_يميل_جاورني_يميل_باونسيس": "createsend.journey_email.JourneyEmail.bounces",
    "كريتيسيند_جاورني_يميل_جاورني_يميل_جلب_جاورني_يميل_ريسبونس": "createsend.journey_email.JourneyEmail.get_journey_email_response",
    "كريتيسيند_جاورني_يميل_جاورني_يميل_ريسيبينتس": "createsend.journey_email.JourneyEmail.recipients",
    "كريتيسيند_جاورني_يميل_جاورني_يميل_كليكس": "createsend.journey_email.JourneyEmail.clicks",
    "كريتيسيند_جاورني_يميل_جاورني_يميل_وبينس": "createsend.journey_email.JourneyEmail.opens",
    "كريتيسيند_جاورني_يميل_جاورني_يميل_وري_فور": "createsend.journey_email.JourneyEmail.uri_for",
    "كريتيسيند_جاورني_يميل_جاورني_يميل_ونسوبسكريبيس": "createsend.journey_email.JourneyEmail.unsubscribes",
    "كريتيسيند_سوبسكريبير_سوبسكريبير": "createsend.subscriber.Subscriber",
    "كريتيسيند_سوبسكريبير_سوبسكريبير_أضف": "createsend.subscriber.Subscriber.add",
    "كريتيسيند_سوبسكريبير_سوبسكريبير_احذف": "createsend.subscriber.Subscriber.delete",
    "كريتيسيند_سوبسكريبير_سوبسكريبير_جلب": "createsend.subscriber.Subscriber.get",
    "كريتيسيند_سوبسكريبير_سوبسكريبير_حدّث": "createsend.subscriber.Subscriber.update",
    "كريتيسيند_سوبسكريبير_سوبسكريبير_هيستوري": "createsend.subscriber.Subscriber.history",
    "كريتيسيند_سوبسكريبير_سوبسكريبير_ونسوبسكريب": "createsend.subscriber.Subscriber.unsubscribe",
    "كريتيسيند_سوبسكريبير_سوبسكريبير_يمبورت_سوبسكريبيرس": "createsend.subscriber.Subscriber.import_subscribers",
    "كريتيسيند_سيجمينت_سيجمينت": "createsend.segment.Segment",
    "كريتيسيند_سيجمينت_سيجمينت_أضف_روليجراوب": "createsend.segment.Segment.add_rulegroup",
    "كريتيسيند_سيجمينت_سيجمينت_إنشاء": "createsend.segment.Segment.create",
    "كريتيسيند_سيجمينت_سيجمينت_احذف": "createsend.segment.Segment.delete",
    "كريتيسيند_سيجمينت_سيجمينت_امسح_روليس": "createsend.segment.Segment.clear_rules",
    "كريتيسيند_سيجمينت_سيجمينت_حدّث": "createsend.segment.Segment.update",
    "كريتيسيند_سيجمينت_سيجمينت_ديتيلس": "createsend.segment.Segment.details",
    "كريتيسيند_سيجمينت_سيجمينت_سوبسكريبيرس": "createsend.segment.Segment.subscribers",
    "كريتيسيند_سيجمينت_سيجمينت_وري_فور": "createsend.segment.Segment.uri_for",
    "كريتيسيند_قائمة_قائمة": "createsend.list.List",
    "كريتيسيند_قائمة_قائمة_إحصاءات": "createsend.list.List.stats",
    "كريتيسيند_قائمة_قائمة_إنشاء": "createsend.list.List.create",
    "كريتيسيند_قائمة_قائمة_إنشاء_كوستوم_فيلد": "createsend.list.List.create_custom_field",
    "كريتيسيند_قائمة_قائمة_إنشاء_ويبهوك": "createsend.list.List.create_webhook",
    "كريتيسيند_قائمة_قائمة_احذف": "createsend.list.List.delete",
    "كريتيسيند_قائمة_قائمة_احذف_كوستوم_فيلد": "createsend.list.List.delete_custom_field",
    "كريتيسيند_قائمة_قائمة_احذف_ويبهوك": "createsend.list.List.delete_webhook",
    "كريتيسيند_قائمة_قائمة_اكتيف": "createsend.list.List.active",
    "كريتيسيند_قائمة_قائمة_باونسيد": "createsend.list.List.bounced",
    "كريتيسيند_قائمة_قائمة_تيست_ويبهوك": "createsend.list.List.test_webhook",
    "كريتيسيند_قائمة_قائمة_حدّث": "createsend.list.List.update",
    "كريتيسيند_قائمة_قائمة_حدّث_كوستوم_فيلد": "createsend.list.List.update_custom_field",
    "كريتيسيند_قائمة_قائمة_حدّث_كوستوم_فيلد_خيارات": "createsend.list.List.update_custom_field_options",
    "كريتيسيند_قائمة_قائمة_ديتيلس": "createsend.list.List.details",
    "كريتيسيند_قائمة_قائمة_ديليتيد": "createsend.list.List.deleted",
    "كريتيسيند_قائمة_قائمة_سيجمينتس": "createsend.list.List.segments",
    "كريتيسيند_قائمة_قائمة_عطّل_ويبهوك": "createsend.list.List.deactivate_webhook",
    "كريتيسيند_قائمة_قائمة_فعّل_ويبهوك": "createsend.list.List.activate_webhook",
    "كريتيسيند_قائمة_قائمة_كوستوم_فيلدس": "createsend.list.List.custom_fields",
    "كريتيسيند_قائمة_قائمة_وري_فور": "createsend.list.List.uri_for",
    "كريتيسيند_قائمة_قائمة_ونسوبسكريبيد": "createsend.list.List.unsubscribed",
    "كريتيسيند_قائمة_قائمة_ونكونفيرميد": "createsend.list.List.unconfirmed",
    "كريتيسيند_قائمة_قائمة_ويبهوكس": "createsend.list.List.webhooks",
    "كريتيسيند_كامبيجن_كامبيجن": "createsend.campaign.Campaign",
    "كريتيسيند_كامبيجن_كامبيجن_إنشاء": "createsend.campaign.Campaign.create",
    "كريتيسيند_كامبيجن_كامبيجن_إنشاء_فروم_تيمبلات": "createsend.campaign.Campaign.create_from_template",
    "كريتيسيند_كامبيجن_كامبيجن_احذف": "createsend.campaign.Campaign.delete",
    "كريتيسيند_كامبيجن_كامبيجن_باونسيس": "createsend.campaign.Campaign.bounces",
    "كريتيسيند_كامبيجن_كامبيجن_ريسيبينتس": "createsend.campaign.Campaign.recipients",
    "كريتيسيند_كامبيجن_كامبيجن_سبام": "createsend.campaign.Campaign.spam",
    "كريتيسيند_كامبيجن_كامبيجن_سوماري": "createsend.campaign.Campaign.summary",
    "كريتيسيند_كامبيجن_كامبيجن_سيند": "createsend.campaign.Campaign.send",
    "كريتيسيند_كامبيجن_كامبيجن_سيند_بريفيو": "createsend.campaign.Campaign.send_preview",
    "كريتيسيند_كامبيجن_كامبيجن_كليكس": "createsend.campaign.Campaign.clicks",
    "كريتيسيند_كامبيجن_كامبيجن_ليستس_اند_سيجمينتس": "createsend.campaign.Campaign.lists_and_segments",
    "كريتيسيند_كامبيجن_كامبيجن_وبينس": "createsend.campaign.Campaign.opens",
    "كريتيسيند_كامبيجن_كامبيجن_وري_فور": "createsend.campaign.Campaign.uri_for",
    "كريتيسيند_كامبيجن_كامبيجن_ونستشيدول": "createsend.campaign.Campaign.unschedule",
    "كريتيسيند_كامبيجن_كامبيجن_ونسوبسكريبيس": "createsend.campaign.Campaign.unsubscribes",
    "كريتيسيند_كامبيجن_كامبيجن_يميل_كلينت_وساج": "createsend.campaign.Campaign.email_client_usage",
    "كريتيسيند_كريتيسيند_إنشاء_سيند": "createsend.createsend.CreateSend",
    "كريتيسيند_كريتيسيند_إنشاء_سيند_أساس": "createsend.createsend.CreateSendBase",
    "كريتيسيند_كريتيسيند_إنشاء_سيند_أساس_اوث": "createsend.createsend.CreateSendBase.auth",
    "كريتيسيند_كريتيسيند_إنشاء_سيند_أساس_اوثوريز_ورل": "createsend.createsend.CreateSendBase.authorize_url",
    "كريتيسيند_كريتيسيند_إنشاء_سيند_أساس_بويلد_ورل": "createsend.createsend.CreateSendBase.build_url",
    "كريتيسيند_كريتيسيند_إنشاء_سيند_أساس_ريفريش_توكين": "createsend.createsend.CreateSendBase.refresh_token",
    "كريتيسيند_كريتيسيند_إنشاء_سيند_أساس_ستوب_ريكويست": "createsend.createsend.CreateSendBase.stub_request",
    "كريتيسيند_كريتيسيند_إنشاء_سيند_أساس_ماك_ريكويست": "createsend.createsend.CreateSendBase.make_request",
    "كريتيسيند_كريتيسيند_إنشاء_سيند_أساس_هاندل_ريسبونس": "createsend.createsend.CreateSendBase.handle_response",
    "كريتيسيند_كريتيسيند_إنشاء_سيند_أساس_يكستشانج_توكين": "createsend.createsend.CreateSendBase.exchange_token",
    "كريتيسيند_كريتيسيند_إنشاء_سيند_ادمينيستراتورس": "createsend.createsend.CreateSend.administrators",
    "كريتيسيند_كريتيسيند_إنشاء_سيند_بيلينج_ديتيلس": "createsend.createsend.CreateSend.billing_details",
    "كريتيسيند_كريتيسيند_إنشاء_سيند_تيميزونيس": "createsend.createsend.CreateSend.timezones",
    "كريتيسيند_كريتيسيند_إنشاء_سيند_جلب_بريماري_كونتاكت": "createsend.createsend.CreateSend.get_primary_contact",
    "كريتيسيند_كريتيسيند_إنشاء_سيند_خطأ": "createsend.createsend.CreateSendError",
    "كريتيسيند_كريتيسيند_إنشاء_سيند_سيستيمدات": "createsend.createsend.CreateSend.systemdate",
    "كريتيسيند_كريتيسيند_إنشاء_سيند_ضبط_بريماري_كونتاكت": "createsend.createsend.CreateSend.set_primary_contact",
    "كريتيسيند_كريتيسيند_إنشاء_سيند_كاونتريس": "createsend.createsend.CreateSend.countries",
    "كريتيسيند_كريتيسيند_إنشاء_سيند_كلينتس": "createsend.createsend.CreateSend.clients",
    "كريتيسيند_كريتيسيند_إنشاء_سيند_يكستيرنال_سيسيون_ورل": "createsend.createsend.CreateSend.external_session_url",
    "كريتيسيند_كريتيسيند_باد_ريكويست": "createsend.createsend.BadRequest",
    "كريتيسيند_كريتيسيند_سيرفير_خطأ": "createsend.createsend.ServerError",
    "كريتيسيند_كريتيسيند_كلينت_خطأ": "createsend.createsend.ClientError",
    "كريتيسيند_كريتيسيند_منتهي_O_اوث_توكين": "createsend.createsend.ExpiredOAuthToken",
    "كريتيسيند_كريتيسيند_نوت_فاوند": "createsend.createsend.NotFound",
    "كريتيسيند_كريتيسيند_ونافيلابل": "createsend.createsend.Unavailable",
    "كريتيسيند_كريتيسيند_وناوثوريزيد": "createsend.createsend.Unauthorized",
    "كريتيسيند_كلينت_كلينت": "createsend.client.Client",
    "كريتيسيند_كلينت_كلينت_إنشاء": "createsend.client.Client.create",
    "كريتيسيند_كلينت_كلينت_احذف": "createsend.client.Client.delete",
    "كريتيسيند_كلينت_كلينت_بيوبل": "createsend.client.Client.people",
    "كريتيسيند_كلينت_كلينت_تاجس": "createsend.client.Client.tags",
    "كريتيسيند_كلينت_كلينت_ترانسفير_كريديتس": "createsend.client.Client.transfer_credits",
    "كريتيسيند_كلينت_كلينت_تيمبلاتيس": "createsend.client.Client.templates",
    "كريتيسيند_كلينت_كلينت_جاورنيس": "createsend.client.Client.journeys",
    "كريتيسيند_كلينت_كلينت_جلب_بريماري_كونتاكت": "createsend.client.Client.get_primary_contact",
    "كريتيسيند_كلينت_كلينت_درافتس": "createsend.client.Client.drafts",
    "كريتيسيند_كلينت_كلينت_ديتيلس": "createsend.client.Client.details",
    "كريتيسيند_كلينت_كلينت_ستشيدوليد": "createsend.client.Client.scheduled",
    "كريتيسيند_كلينت_كلينت_سوبريس": "createsend.client.Client.suppress",
    "كريتيسيند_كلينت_كلينت_سوبريسيونليست": "createsend.client.Client.suppressionlist",
    "كريتيسيند_كلينت_كلينت_سيجمينتس": "createsend.client.Client.segments",
    "كريتيسيند_كلينت_كلينت_ضبط_باسيكس": "createsend.client.Client.set_basics",
    "كريتيسيند_كلينت_كلينت_ضبط_بريماري_كونتاكت": "createsend.client.Client.set_primary_contact",
    "كريتيسيند_كلينت_كلينت_ضبط_بيج_بيلينج": "createsend.client.Client.set_payg_billing",
    "كريتيسيند_كلينت_كلينت_ضبط_مونثلي_بيلينج": "createsend.client.Client.set_monthly_billing",
    "كريتيسيند_كلينت_كلينت_كامبيجنس": "createsend.client.Client.campaigns",
    "كريتيسيند_كلينت_كلينت_ليستس": "createsend.client.Client.lists",
    "كريتيسيند_كلينت_كلينت_ليستس_فور_يميل": "createsend.client.Client.lists_for_email",
    "كريتيسيند_كلينت_كلينت_وري_فور": "createsend.client.Client.uri_for",
    "كريتيسيند_كلينت_كلينت_ونسوبريس": "createsend.client.Client.unsuppress",
    "كريتيسيند_وتيلس_جسون_إلى_بي": "createsend.utils.json_to_py",
    "كريتيسيند_وتيلس_جلب_فاكير": "createsend.utils.get_faker",
    "كريتيسيند_وتيلس_سيرتيفيكات_خطأ": "createsend.utils.CertificateError",
    "كريتيسيند_وتيلس_طابق_هوستنام": "createsend.utils.match_hostname",
    "كريتيسيند_وتيلس_فاليدات_كونسينت_إلى_تراك": "createsend.utils.validate_consent_to_track",
    "كريتيسيند_وتيلس_فيريفيد_HTTPS_كونيكتيون": "createsend.utils.VerifiedHTTPSConnection",
    "كريتيسيند_وتيلس_فيريفيد_HTTPS_كونيكتيون_كونيكت": "createsend.utils.VerifiedHTTPSConnection.connect",
    "كريتيسيند_وتيلس_قاموس_إلى_وبجيكت": "createsend.utils.dict_to_object",
}

CREATESEND_CONSTS = {
}

IMPORT_MODULES = ['createsend', 'createsend.administrator', 'createsend.campaign', 'createsend.client', 'createsend.createsend', 'createsend.journey', 'createsend.journey_email', 'createsend.list', 'createsend.person', 'createsend.segment', 'createsend.subscriber', 'createsend.template', 'createsend.transactional', 'createsend.utils']
IMPORT_CHECK = r"(?<![\w.])(?:createsend)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CREATESEND_HELP = [
    "# createsend - مكتبة createsend للغة APL",
]

_CREATESEND_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _createsend_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CREATESEND_CONSTS:
        return CREATESEND_CONSTS[word]
    if word in CREATESEND_FUNCS:
        return CREATESEND_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CREATESEND_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CREATESEND_TOKEN.sub(_createsend_replace, text)
