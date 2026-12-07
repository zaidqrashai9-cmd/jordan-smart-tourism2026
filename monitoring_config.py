"""Media-unit discovery additions, 2026-12-07. No UI filters or source allowlist."""
AR_KEYWORDS = [
 'أخبار السياحة الأردنية', 'وزارة السياحة والآثار الأردنية', 'عماد حجازين',
 'وزير السياحة والآثار الدكتور عماد حجازين', 'هيئة تنشيط السياحة الأردنية',
 'دائرة الآثار العامة الأردنية', 'امين عام وزارة السياحة والآثار', 'محمد المجالي',
 'القطاع السياحي في الأردن', 'السياحة في الأردن', 'السياحة الأردنية',
 'البترا', 'العقبة', 'وادي رم', 'البحر الميت', 'أردننا جنة',
 'أزمة السياحة الأردنية', 'تراجع السياحة في الأردن', 'تحديات القطاع السياحي الأردني',
 'شكاوى السياح في الأردن', 'خسائر القطاع السياحي', 'انخفاض أعداد السياح',
 'انتعاش السياحة الأردنية', 'نمو السياحة في الأردن', 'إنجازات وزارة السياحة',
 'نجاحات القطاع السياحي الأردني', 'الاستثمارات السياحية في الأردن',
]
EN_KEYWORDS = [
 'Jordan Tourism', 'Tourism in Jordan', 'Jordan Tourism News', 'Visit Jordan',
 'Jordan Travel', 'Jordan Tourism Industry', 'Jordan Ministry of Tourism',
 'Jordan Tourism Board', 'Jordan Tourism Minister', 'Imad Hijazeen',
 'Petra Jordan', 'Aqaba Jordan', 'Wadi Rum Jordan', 'Dead Sea Jordan', 'Jerash Jordan',
 'Jordan Archaeological Sites', 'Jordan Eco Tourism', 'Jordan Adventure Tourism', 'Jordan Medical Tourism',
]
SECRETARY_NAMES = ['محمد المجالي', 'محمد مجالي', 'Mohammad Al Majali', 'Mohammad Al-Majali',
 'Mohammed Al Majali', 'Mohammed Al-Majali', 'Muhammad Al Majali', 'Mohammad Majali', 'Mohammed Majali']
SECRETARY_ROLES = ['أمين عام وزارة السياحة والآثار', 'امين عام وزارة السياحة والاثار',
 'الأمين العام لوزارة السياحة والآثار', 'امين عام وزارة السياحة',
 'Secretary General of the Ministry of Tourism', 'Secretary-General of the Ministry of Tourism',
 'Tourism Ministry Secretary General', 'Tourism Ministry Secretary-General']
# Public web domains only. A configured target is NOT a claim of API access,
# a live audio transcription service, or complete social-page coverage.
SOURCE_TARGETS = [
 ('وكالة الأنباء الأردنية', 'petra.gov.jo'), ('المملكة', 'almamlakatv.com'),
 ('رؤيا الإخباري', 'royanews.tv'), ('سرايا', 'sarayanews.com'),
 ('خبرني', 'khaberni.com'), ('التاج الإخباري', 'altaj.news'),
 ('Jordan Times', 'jordantimes.com'), ('Reuters', 'reuters.com'),
 ('هلا أخبار', 'hala.jo'), ('إذاعة الأمن العام', 'amenfm.jo'),
 ('إذاعة حسنى', 'husna.fm'), ('إذاعة عين', 'ainfm.com'),
 ('رم نيوز', 'rumonline.net'), ('عمون', 'ammonnews.net'),
 ('الدستور', 'addustour.com'), ('الغد', 'alghad.com'), ('الرأي', 'alrai.com'),
 ('التلفزيون الأردني', 'jrtv.gov.jo'), ('الوكيل الإخباري', 'alwakeelnews.com'),
 ('رئاسة الوزراء', 'pm.gov.jo'), ('الديوان الملكي', 'rhc.jo'),
]

def requested_queries():
    result=[]
    for phrase in AR_KEYWORDS + EN_KEYWORDS:
        query='"'+phrase+'"'
        if phrase=='محمد المجالي':query+=' (سياحة OR السياحة OR آثار OR الآثار)'
        if phrase in ('امين عام وزارة السياحة والآثار','خسائر القطاع السياحي','انخفاض أعداد السياح','إنجازات وزارة السياحة'):
            query+=' (الأردن OR الاردن OR الأردنية OR الاردنية)'
        result.append(query)
    # Spelling variations are discovery-only and do not bypass relevance.
    for name in SECRETARY_NAMES:
        result.append('"'+name+'" '+('(سياحة OR السياحة OR آثار)' if not name.isascii() else '(Jordan OR Jordanian) (tourism OR antiquities)'))
    return list(dict.fromkeys(result))


def source_queries():
    result=[]
    for name,domain in SOURCE_TARGETS:
        result.append('site:'+domain+' (سياحة OR السياحة OR سياحي OR السياحي OR السياح OR آثار OR تراث OR حجازين OR "محمد المجالي" OR "أردننا جنة") (الأردن OR الاردن OR الأردنية OR الاردنية OR البترا OR العقبة OR "وادي رم")')
        result.append('site:'+domain+' (Jordan OR Jordanian OR Petra OR Aqaba OR "Wadi Rum") (tourism OR tourist OR travel OR heritage OR archaeology OR antiquities OR Hijazin OR Hijazeen)')
    return result
