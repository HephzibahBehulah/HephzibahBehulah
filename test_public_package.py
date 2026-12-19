import json,re,subprocess,unittest
from pathlib import Path
from PIL import Image
R=Path(__file__).parent
class PublicPackageTests(unittest.TestCase):
 def test_pdf_text_pages_and_privacy(self):
  for name,pages in [('CV',2),('Resume',1)]:
   path=R/'documents'/f'Isaac-Oluwole-Adigun-{name}.pdf'
   info=subprocess.check_output(['pdfinfo',str(path)],text=True)
   self.assertRegex(info,r'Pages:\s+'+str(pages)+r'\b')
   self.assertRegex(info,r'Tagged:\s+yes')
   text=subprocess.check_output(['pdftotext',str(path),'-'],text=True)
   # PDF line wrapping can split a course title across two lines.
   text=' '.join(text.split())
   for value in ['Isaac Oluwole Adigun','Hamburg','Higher National Diploma','IU International University','02/2025' if name=='CV' else 'Feb 2025','02/2026' if name=='CV' else 'Feb 2026','Forschungskonzept' if name=='CV' else 'research proposal','Python Foundations','Cybersecurity Beginners']:self.assertIn(value,text)
   self.assertNotRegex(text.lower(),r'paused after|programme paused|basc|bachelor of applied science')
   for value in ['@gmail.com','Shanghaiallee','sediment://','attachment_id']:self.assertNotIn(value,text)
   self.assertNotRegex(text,r'\+49[\d\s]{6,}')
 def test_real_media_and_captions(self):
  v=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(R/'media/profile-intro.mp4')]))
  self.assertAlmostEqual(float(v['format']['duration']),20,delta=.1)
  self.assertEqual(len(v['streams']),1)
  self.assertEqual(v['streams'][0]['codec_name'],'h264')
  self.assertEqual((v['streams'][0]['width'],v['streams'][0]['height']),(1280,720))
  with Image.open(R/'media/profile-preview.gif') as im:
   self.assertGreater(im.n_frames,4)
   self.assertEqual(im.size,(640,360))
  captions=(R/'media/profile-intro.vtt').read_text();self.assertTrue(captions.startswith('WEBVTT'));self.assertIn('00:20.000',captions)
 def test_public_facts_and_local_asset_targets(self):
  d=json.loads((R/'profile_data.json').read_text())
  self.assertNotIn('company',d['experience'][0])
  self.assertIn('Elektroniker',d['experience'][0]['role'])
  self.assertNotIn('/de/das-team/',(R/'index.html').read_text())
  self.assertEqual(len(d['courses']),4);self.assertEqual(len(d['workshops']),4)
  iu=d['education'][1]
  self.assertEqual(iu['name'],'Cybersecurity studies')
  self.assertEqual(iu['dates'],'Feb 2025 – Feb 2026')
  self.assertIn('research proposal',iu['note'])
  self.assertNotIn('paused',iu['note'])
  self.assertEqual(d['figure']['commit'],'cc8294a02227acb2d0c5969275ad61958484c616')
  with Image.open(R/'assets/loan-correlation.png') as im:im.verify()
  for path in set(re.findall(r'\./[\w./-]+\.(?:svg|pdf|mp4|gif|vtt|md)',(R/'README.md').read_text())):self.assertTrue((R/path).is_file(),path)
  for path in R.rglob('*.pdf'):self.assertIn(path.name,['Isaac-Oluwole-Adigun-CV.pdf','Isaac-Oluwole-Adigun-Resume.pdf'])
if __name__=='__main__':unittest.main()
