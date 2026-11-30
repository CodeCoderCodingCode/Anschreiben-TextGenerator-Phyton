import subprocess,sys,tempfile,unittest
from pathlib import Path

class LetterTests(unittest.TestCase):
 def test_recipient_street_and_name_in_both_languages(self):
  answers=['Test','Person','Example Street','1','Example City','12345','01234','test@example.test','Developer','Example Company','y','y','Jane','Doe','Company Street','2','Other City','23456','y']
  with tempfile.TemporaryDirectory() as directory:
   result=subprocess.run([sys.executable,str(Path(__file__).resolve().parents[1]/'main.py')],input='\n'.join(answers)+'\n',text=True,capture_output=True,cwd=directory,timeout=5)
   self.assertEqual(result.returncode,0,result.stderr)
   for filename in ['cover_letter.txt','Anschreiben.txt']:
    text=(Path(directory)/filename).read_text()
    self.assertIn('Jane Doe\nCompany Street 2\n23456 Other City',text)
    self.assertIn(str(Path(directory)/filename),result.stdout)

if __name__=='__main__':unittest.main()
