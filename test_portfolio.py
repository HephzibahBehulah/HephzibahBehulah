import json,unittest
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
R=Path(__file__).parent
class Links(HTMLParser):
 def __init__(self):super().__init__();self.targets=[]
 def handle_starttag(self,tag,attrs):
  for k,v in attrs:
   if k in ('href','src','poster') and v and not v.startswith(('https:','http:','#','data:')):self.targets.append(urlsplit(v).path)
class PortfolioTests(unittest.TestCase):
 def test_local_targets_and_evidence(self):
  s=(R/'index.html').read_text();p=Links();p.feed(s)
  for target in p.targets:self.assertTrue((R/target).is_file(),target)
  self.assertEqual(len(list((R/'assets/credentials').glob('*.png'))),8)
  for value in ['@gmail.com','sediment://','SUPABASE','Shanghaiallee']:self.assertNotIn(value,s)
 def test_metrics_from_confusion_matrices(self):
  d=json.loads((R/'assets/model-evidence.json').read_text())
  self.assertEqual(len(d['models']),6)
  for m in d['models']:
   (tn,fp),(fn,tp)=m['confusion_matrix'];self.assertEqual(tn+fp+fn+tp,199980)
   self.assertAlmostEqual(m['accuracy'],100*(tn+tp)/(tn+fp+fn+tp),delta=.005)
   self.assertAlmostEqual(m['recall'],100*tp/(tp+fn),delta=.005)
   self.assertAlmostEqual(m['precision'],100*tp/(tp+fp),delta=.005)
if __name__=='__main__':unittest.main()
