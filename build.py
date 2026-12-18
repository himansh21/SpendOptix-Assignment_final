import json,csv,io
from pathlib import Path
raw='''property_name,type,cpm_inr,monthly_users
JioHotstar,OTT,155,"350,000,000"
DramaBox - Stream Drama Shorts,OTT,155,"7,350,000"
Hindi News:Aaj Tak Live TV App,OTT,110,"15,000,000"
"ZEE5: Movies, TV Shows, Series",OTT,180,"79,000,000"
Viki: Asian Dramas & Movies,OTT,180,"800,000"
JioTV+: LiveTV & OTTs,OTT,155,"18,000,000"
Sun NXT - Live TV & Movies,OTT,245,"12,500,000"
Plex: Find Movies & TV Shows,OTT,265,"200,000"
Soda Reels - Drama & show,OTT,110,"150,000"
Fun Drama - Watch Short Dramas,OTT,155,"50,000"
Coolita Channel,CTV,205,"2,000,000"
JioHotstar,CTV,220,"35,000,000"
Jiotv+,CTV,165,"18,000,000"
Browser TV Web - BrowseHere,CTV,220,"3,000,000"
TCL CHANNEL,CTV,220,"3,500,000"
Jio Setup Box,CTV,165,"15,000,000"
Xiaomi TV+: Watch Live TV,CTV,245,"5,846,400"
SAMSUNG TV PLUS,CTV,330,"8,000,000"
"ZEE5: Movies, TV Shows, Series",CTV,235,"7,500,000"
MovieArk: Stream Movies & Live,CTV,220,"1,245,600"
moneycontrol.com,Web,85,"44,860,000"
newsbytesapp.com,Web,80,"15,000,000"
cricbuzz.com,Web,70,"60,000,000"
navbharattimes.indiatimes.com,Web,70,"40,000,000"
learncbse.in,Web,70,"10,000,000"
hindustantimes.com,Web,70,"60,000,000"
livehindustan.com,Web,70,"45,000,000"
jagran.com,Web,70,"50,000,000"
eenadu.net,Web,70,"20,000,000"
aajtak.in,Web,70,"70,000,000"
'''
# name, categories, languages, female, age profile, metro %, income profile, affinity, caution
meta='''JioHotstar|Sports,Entertainment,Kids|Hindi,English,Tamil,Telugu,Kannada,Malayalam,Bengali,Marathi|43|22,34,23,13,8|38|14,24,32,20,10|Cricket fans,Movie buffs,Young parents|
DramaBox|Entertainment|Hindi,English|65|30,38,19,9,4|42|9,20,34,25,12|Drama fans|Indian availability and ad formats unverified
Aaj Tak|News|Hindi|37|18,30,25,17,10|30|8,19,34,25,14|News readers|
ZEE5|Entertainment,Regional,Kids|Hindi,English,Tamil,Telugu,Kannada,Malayalam,Bengali,Marathi,Punjabi,Gujarati,Odia|54|24,32,23,13,8|35|11,22,33,23,11|Movie buffs,Drama fans,Young parents|
Viki|Entertainment|English|72|38,36,16,7,3|55|15,27,32,18,8|Drama fans|Indian ad availability unverified; subtitle languages not verified
JioTV+|Entertainment,News,Sports|Hindi,English,Tamil,Telugu,Kannada,Malayalam,Bengali,Marathi|44|19,31,26,15,9|43|18,28,30,17,7|Movie buffs,Cricket fans,News readers|OTT and CTV MAU identical; overlap unknown
Sun NXT|Entertainment,Regional|Tamil,Telugu,Kannada,Malayalam|53|20,31,25,15,9|32|10,21,34,24,11|Movie buffs,Drama fans|
Plex|Entertainment|English|35|24,38,23,10,5|58|22,30,28,14,6|Movie buffs|Indian ad availability unverified
Soda Reels|Entertainment|English,Hindi|63|34,37,18,8,3|40|8,19,33,26,14|Drama fans|Indian availability unverified
Fun Drama|Entertainment|English,Hindi|66|35,36,18,8,3|41|7,18,34,27,14|Drama fans|Indian availability unverified
Coolita Channel|Entertainment|English,Hindi|45|16,30,28,17,9|39|12,24,34,21,9|Movie buffs|Indian ad availability unverified
JioHotstar|Sports,Entertainment,Kids|Hindi,English,Tamil,Telugu,Kannada,Malayalam,Bengali,Marathi|46|17,30,27,17,9|51|24,30,27,14,5|Cricket fans,Movie buffs,Young parents|
JioTV+|Entertainment,News,Sports|Hindi,English,Tamil,Telugu,Kannada,Malayalam,Bengali,Marathi|46|16,29,28,17,10|49|23,29,29,14,5|Movie buffs,Cricket fans,News readers|OTT and CTV MAU identical; overlap unknown
BrowseHere|Utilities|English,Hindi|36|23,36,25,11,5|47|17,27,32,17,7|Tech enthusiasts|Browser video ad supply unverified
TCL Channel|Entertainment|English,Hindi|45|17,30,27,17,9|48|20,29,30,15,6|Movie buffs|Indian ad availability unverified
Jio Set-top Box|Entertainment,News,Sports|Hindi,English,Tamil,Telugu|47|15,28,29,18,10|46|21,29,30,15,5|Movie buffs,News readers,Cricket fans|Hardware is not a verified standalone ad property; possible JioTV+ overlap
Xiaomi TV+|Entertainment,News|Hindi,English|43|20,34,26,13,7|48|16,28,33,17,6|Movie buffs,News readers|
Samsung TV Plus|Entertainment,News|Hindi,English|46|16,30,28,17,9|57|29,31,25,11,4|Movie buffs,News readers|High CPM flagged; retained as plausible premium CTV rate
ZEE5|Entertainment,Regional,Kids|Hindi,English,Tamil,Telugu,Kannada,Malayalam,Bengali,Marathi,Punjabi,Gujarati,Odia|55|18,30,27,16,9|48|21,29,30,15,5|Movie buffs,Drama fans,Young parents|
MovieArk|Entertainment|English,Hindi|44|21,34,25,13,7|43|13,25,33,20,9|Movie buffs|Indian availability unverified
Moneycontrol|Finance,News|English,Hindi|26|15,34,30,15,6|58|29,32,25,10,4|Investors,Auto intenders|
NewsBytes|News|English,Hindi|39|30,37,20,9,4|52|15,26,32,19,8|News readers|
Cricbuzz|Sports|English,Hindi,Tamil,Telugu,Kannada,Bengali,Marathi|18|32,35,20,9,4|34|10,22,34,23,11|Cricket fans|
Navbharat Times|News,Regional|Hindi|38|20,31,25,15,9|37|9,21,34,24,12|News readers|
LearnCBSE|Education|English|53|46,24,18,8,4|34|9,22,35,23,11|Students,Young parents|Adult age distribution conditional; minors not measured
Hindustan Times|News,Lifestyle|English|44|25,34,23,12,6|55|20,29,30,15,6|News readers,Auto intenders|
Live Hindustan|News,Regional|Hindi|39|22,31,25,14,8|25|6,16,33,28,17|News readers|
Jagran|News,Regional|Hindi|40|21,31,25,15,8|27|7,17,34,27,15|News readers|
Eenadu|News,Regional|Telugu|41|19,30,26,16,9|29|8,19,35,25,13|News readers|
Aaj Tak|News|Hindi|38|22,32,24,14,8|31|8,19,34,25,14|News readers|'''
rows=list(csv.DictReader(Path(__file__).with_name("sample.csv").open())); data=[]
for i,(r,m) in enumerate(zip(rows,meta.splitlines())):
 n,c,l,f,a,metro,inc,aff,note=m.split('|'); t=r['type']; p=int(r['cpm_inr']); u=int(r['monthly_users'].replace(',','')); f=int(f); metro=int(metro)
 data.append(dict(name=n,env=t,raw=r,cpm=p,floor=round(p*{'OTT':.75,'CTV':.8,'Web':.7}[t]),users=u,platform={'OTT':['Android','iOS','Web','CTV/Smart TV'],'CTV':['CTV/Smart TV'],'Web':['Web']}[t],media=['Display','Video'] if t=='Web' else (['Display'] if n=='BrowseHere' else ['Video']),category=c.split(','),language=l.split(','),gender=[95-f,f,5],age=list(map(int,a.split(','))),income=list(map(int,inc.split(','))),metro=metro,affinity=aff.split(','),note=note,flag=bool(note and ('unverified' in note or 'Hardware' in note))))
# Group canonical property names while preserving separate inventory offers.
assert len(data)==30
for d in data:
 assert all(sum(d[k])==100 for k in ['gender','age','income']) and 0<d['floor']<=d['cpm'] and d['users']>0
assert len(rows)==len(meta.splitlines())
assert len({d['name'] for d in data})==26
Path(__file__).with_name('data.json').write_text(json.dumps(data,indent=2))

Path(__file__).with_name("index.html").write_text(Path(__file__).with_name("template.html").read_text().replace("__DATA__",json.dumps(data,ensure_ascii=False)))
