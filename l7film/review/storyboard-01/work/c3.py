import sys
sys.path.insert(0,'/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l7film/review/storyboard-01/work')
from m import *
for t in ["If hoarseness or discomfort lasts more than a couple of weeks,","see a doctor (a GP or an ear, nose and throat specialist).","If it’s very painful, or breathing or swallowing is hard,","get help straight away."]:
    print(round(measure(t,'inter',40)[0]), t)
for t,s in [('Easy',44),('Workable',44),('Effortful',44),('Uncomfortable',44),('Easy',30),('Uncomfortable',30)]:
    print(t,s,round(measure(t,'outfit',s)[0]))
for t in ["Sore, hoarse or unwell today? Just listen along.","Lesson 3’s care lines still apply: stop if your voice feels scratchy or hoarse."]:
    print(len(t.split()), t)
print(box('“Twinkle”: 9 of 24 semitones',1010,456,40))
print(box('Nothing listens',900,640,30), box('listening along? watch the line',1150,640,32))
print('doctor 7-line widest', max(round(measure(t,'inter',40)[0]) for t in ["If hoarseness or discomfort lasts","more than a couple of weeks,","see a doctor (a GP or an ear,","nose and throat specialist).","If it’s very painful, or breathing","or swallowing is hard,","get help straight away."]))
print('QUICK CHECK', box('QUICK CHECK',120,110,30,'mono'), box('What does a siren look like?',960,104,56,'serif','c'))
print('Your siren', box('Your siren',256,200,64,'serif'), box('How did that feel?',262,200,64,'serif'))
print('a smooth hill', box('a smooth hill · no steps',960,750,56,'serif','c'))
