"""Discovery additions must preserve the original geographic/topic gates."""
import sys,pathlib,unittest,datetime as dt
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]))
import monitor as m
import monitoring_config as c

class SearchConfigurationTests(unittest.TestCase):
 def test_all_requested_phrases_and_sources_are_searched(self):
  queries=m.expanded_queries()
  self.assertEqual(len(queries),len(set(queries)))
  for phrase in c.AR_KEYWORDS+c.EN_KEYWORDS:
   self.assertTrue(any('"'+phrase+'"' in q for q in queries),phrase)
  self.assertEqual(len(c.SOURCE_TARGETS),21)
  for name,domain in c.SOURCE_TARGETS:
   self.assertEqual(sum(q.startswith('site:'+domain+' ') for q in queries),2,name)
  self.assertIn('"عجلون" OR', ' '.join(queries))
  self.assertTrue(any('الكرك' in q for q in queries))
 def test_keywords_are_not_extra_ui_filters(self):
  self.assertEqual(list(m.KEYWORD_GROUPS),['وزارة السياحة والآثار الأردنية','عماد حجازين','وزير السياحة والآثار الدكتور عماد حجازين'])
  self.assertFalse(m.TRANSLATION_ENABLED)
  self.assertEqual(m.RETENTION_DAYS,4)
  self.assertEqual(m.REFRESH_INTERVAL_MS,3600000)
 def test_secretary_name_needs_context(self):
  self.assertEqual(m.relevance({'title':'أمين عام وزارة السياحة والآثار محمد المجالي يبحث تطوير الخدمات'}),'مباشر')
  self.assertEqual(m.relevance({'title':'لقاء اقتصادي','body':'الأمين العام لوزارة السياحة والآثار محمد المجالي يتحدث عن تطوير القطاع'}),'مباشر')
  self.assertNotIn(m.relevance({'title':'محمد المجالي يناقش التعليم في الأردن'}),('مباشر','غير مباشر'))
  self.assertEqual(m.relevance({'title':'خسائر القطاع السياحي في مصر'}),'مستبعد')
  self.assertEqual(m.relevance({'title':'Michael Jordan discusses tourism in Egypt'}),'مستبعد')
 def test_body_keywords_and_variants(self):
  self.assertEqual(m.relevance({'title':'لقاء جديد','body':'Jordan Ministry of Tourism discusses Jordan Eco Tourism investments.'}),'مباشر')
  self.assertEqual(m.relevance({'title':'أخبار اليوم','body':'تراجع السياحة في الأردن وشكاوى السياح في الأردن'}),'مباشر')
  self.assertTrue(m.secretary_official(m.normalized('أَمِين عام وزارة السياحة والآثار مُحَمَّد المَجالي')))
 def test_publication_time_filters_and_retention_unchanged(self):
  now=dt.datetime(2026,12,7,12,tzinfo=dt.timezone.utc)
  r={'published':(now-dt.timedelta(hours=1)).strftime('%a, %d %b %Y %H:%M:%S GMT')}
  self.assertTrue(m.matches_period(r,'آخر 3 ساعات',now));self.assertTrue(m.matches_period(r,'اليوم',now))
  stale={'published':(now-dt.timedelta(days=5)).strftime('%a, %d %b %Y %H:%M:%S GMT')}
  self.assertEqual(m.prune_archive({'items':[r,stale]},now)['items'],[r])
if __name__=='__main__':unittest.main()
