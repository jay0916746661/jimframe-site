"""@jimframe K01 閉眼公式、K02 比耶、K03 老照片不笑"""
import sys;sys.path.insert(0,'/tmp/vv')
import jf18,rv,os
from jf18 import vid,top,render,A,Q
from jf13 import nums
rv.OX.update({'mx51538':.55,'mx43089':.45,'mx4859':.5,'mx4756':.42,'mx4640':.6,'mx42147':.3,'mx41225':.75,'mx42143':.7,'mx4535':.52,'mx4815':.35})
K1s=[(0,vid('mx51538','拍幾張才\n沒人閉眼？','十個人的合照',ss=0,first=True)),
(3.35,vid('mx4257','真的\n有人算過','',ss=0)),
(5.75,vid('mx42147','作家\n＋物理學家','都是澳洲人',ss=0,credit=Q)),
(10.15,vid('mx41180','答案\n很簡單','',ss=2)),
(11.4,vid('mx43089',ss=0,draw=nums([('光線夠亮','人數 ÷ 3',.7,1),('十個人','拍 4 張',2.9,0)],'10 ÷ 3 = 3.3，進位成 4'))),
(16.15,vid('mx42151',ss=0,gain=1.5,draw=nums([('光線比較暗','人數 ÷ 2',.7,1),('晚上十個人','拍 5 張',3.0,0)]))),
(21.85,vid('mx4640','20 人以內\n適用','',ss=0)),
(24.35,vid('mx4064','搞笑\n諾貝爾獎','2006 年，數學獎',ss=0)),
(27.55,vid('mx42143','過年\n全家合照','',ss=0,gain=1.4)),
(28.9,vid('mx34408','先說\n我會連拍','',ss=2)),
(31.4,vid('mx4859','每次閉眼的\n是誰？','留言標他',ss=5))]
C1=[(0,'十個人拍合照，要拍幾張','Ten people, one group photo.'),(1.9,'才不會有人閉眼？','How many shots until no one blinks?'),(3.44,'這件事，真的有人算過','Someone actually did the math.'),(5.82,'一個愛拍照的作家，加上一個物理學家','A writer who takes photos, and a physicist,'),(9.0,'都是澳洲人','both Australian.'),(10.24,'答案很簡單','The answer is simple.'),(11.48,'光線夠亮，就用人數，除以三','Good light: people ÷ 3.'),(14.34,'十個人，拍四張','Ten people: four shots.'),(16.24,'光線比較暗，就用人數，除以二','Dim light: people ÷ 2.'),(19.12,'所以晚上，十個人，要拍五張','At night, ten people: five shots.'),(21.92,'這個方法，適合二十個人以內','Works for groups under 20.'),(24.44,'他們靠這個，拿了搞笑諾貝爾獎','It won them an Ig Nobel Prize.'),(27.64,'過年全家要合照，記得先說一聲','For the family photo, tell them first:'),(30.06,'等一下，我會連拍','I\'ll take several in a row.'),(31.48,'你們家，每次閉眼的，都是誰？','Who always blinks in your family?')]
EP={'k01':(K1s,C1,35.8)}
if os.path.exists('/tmp/vv/jf19b.py'):exec(open('/tmp/vv/jf19b.py').read())
if __name__=='__main__':
    k=sys.argv[1];S,Cp,du=EP[k]
    if len(sys.argv)>2:render('jf',A,S,Cp,sys.argv[2],sys.argv[3],'JIMFRAME',du)
    else:render('jf',A,S,Cp,None,None,'JIMFRAME',du,stills=f'/tmp/st/{k}n.jpg')
