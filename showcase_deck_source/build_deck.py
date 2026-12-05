import html as H, os, sys

W = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(W, "deck.html")

G1, G2, G3 = "#123A26", "#1F5C35", "#3E8E57"      # deep, brand, leaf greens
CREAM, SAND, GOLD, INK = "#F6F3E8", "#E9E3CF", "#E8A92B", "#1B2B22"

CSS = f"""
@page {{ size: 1280px 720px; margin: 0; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ background: #fff; }}
body {{ font-family: 'Inter', 'Liberation Sans', sans-serif; color: {INK}; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
.slide {{ width: 1280px; height: 720px; position: relative; overflow: hidden; page-break-after: always; background: {CREAM}; }}
.slide:last-child {{ page-break-after: auto; }}
.bar {{ position: absolute; left: 0; top: 0; width: 100%; height: 108px; background: {G2}; color: #fff; padding: 22px 56px 0 56px; }}
.bar h1 {{ font-size: 42px; font-weight: 800; letter-spacing: -0.5px; line-height: 1.1; }}
.bar p {{ font-size: 21px; color: #D5EBD9; margin-top: 6px; font-weight: 500; }}
.body {{ position: absolute; left: 56px; right: 56px; top: 132px; bottom: 56px; }}
.foot {{ position: absolute; left: 56px; right: 56px; bottom: 16px; font-size: 14px; color: #5B6B60; display: flex; justify-content: space-between; }}
.chip {{ display: inline-block; background: {SAND}; color: {G1}; border-radius: 999px; padding: 8px 16px; font-size: 19px; font-weight: 600; margin: 0 8px 8px 0; }}
.card {{ background: #fff; border-radius: 16px; box-shadow: 0 2px 10px rgba(18,58,38,.14); padding: 22px 24px; }}
.big {{ font-size: 64px; font-weight: 800; color: {G2}; line-height: 1; }}
.src {{ font-size: 15px; color: #5B6B60; margin-top: 8px; font-weight: 500; }}
.photo {{ border-radius: 14px; background-size: cover; background-position: center; box-shadow: 0 2px 10px rgba(18,58,38,.2); }}
.cap {{ font-size: 15px; color: #4C5C52; margin-top: 6px; }}
.lbl {{ font-size: 15px; letter-spacing: 1.4px; text-transform: uppercase; font-weight: 700; color: {G3}; }}
.t22 {{ font-size: 22px; line-height: 1.32; }}
.t20 {{ font-size: 20px; line-height: 1.32; }}
.t18 {{ font-size: 18px; line-height: 1.3; }}
table {{ border-collapse: collapse; width: 100%; }}
th {{ background: {G2}; color: #fff; text-align: left; font-size: 19px; padding: 10px 14px; }}
td {{ font-size: 19px; padding: 10px 14px; border-bottom: 1px solid #D9D4C0; vertical-align: top; background: #fff; }}
"""

def foot(n, who):
    return f'<div class="foot"><span>Native Groundcover Alternatives at McMaster University</span><span>{("Presenter " + who + "   ") if who else ""}{n} of 12</span></div>'

def slide(inner):
    return f'<section class="slide">{inner}</section>'

def bar(title, sub=""):
    s = f'<p>{sub}</p>' if sub else ''
    return f'<div class="bar"><h1>{title}</h1>{s}</div>'

def img(name, style=""):
    return f'<div class="photo" style="background-image:url(img/{name});{style}"></div>'

slides = []

# 1 Title and hook
slides.append(slide(f"""
<div style="position:absolute;left:0;top:0;width:760px;height:720px;background:{G1};color:#fff;padding:54px 56px;">
  <div class="lbl" style="color:#9ED6AB;">SUSTAIN 3S03 Showcase  December 7, 2026</div>
  <h1 style="font-size:50px;line-height:1.08;font-weight:800;margin-top:18px;letter-spacing:-1px;">Native Groundcover Alternatives to Turf Grass at McMaster University</h1>
  <div style="margin-top:30px;border-left:6px solid {GOLD};padding-left:22px;font-size:29px;line-height:1.3;font-weight:600;color:#FFF7DD;">What if the grass you walk past every day could feed bees instead of needing a mower?</div>
  <div style="position:absolute;left:56px;bottom:54px;right:56px;">
    <div class="t20" style="color:#D5EBD9;">Mehrshid Abdoli, Hadar Al-Ali, Joseph DeGiorgi, Diya Jain, Marchelino Toma</div>
    <div class="t18" style="color:#9ED6AB;margin-top:8px;">Community Project Champion Dr. Susan Dudley, Department of Biology</div>
  </div>
</div>
{img('planting.jpg','position:absolute;left:760px;top:0;width:520px;height:720px;border-radius:0;box-shadow:none;')}
<div style="position:absolute;right:20px;bottom:18px;background:rgba(18,58,38,.82);color:#fff;font-size:15px;padding:6px 12px;border-radius:8px;">Planting day at the McMaster helipad site</div>
"""))

# 2 Problem  (Joseph)
def stat(big, text, src):
    return f'<div class="card" style="width:366px;height:318px;"><div class="big">{big}</div><div class="t22" style="margin-top:14px;">{text}</div><div class="src">{src}</div></div>'
slides.append(slide(bar("Why Campus Turf Needs a Rethink", "Turf is costly to keep and gives pollinators very little to feed on") + f"""
<div class="body">
  <div style="display:flex;gap:30px;">
    {stat('3×','Turf grass may cover about three times the area of any irrigated crop in the United States.','(Milesi et al., 2005)')}
    {stat('2.5×','Yards mowed every three weeks had up to 2.5 times more lawn flowers than yards mowed more often.','(Lerman et al., 2018)')}
    {stat('2 vs 12','Areas mown twice a year held significantly more wild bee species than lawns mown twelve times a year.','(Wastian et al., 2016)')}
  </div>
  <div class="card" style="margin-top:26px;background:{G1};color:#fff;">
    <div class="lbl" style="color:#9ED6AB;">Our campus</div>
    <div class="t22" style="margin-top:6px;">At McMaster, turf needs frequent mowing and upkeep, especially in wet growing seasons. The university wants to know whether native groundcover can handle clay soil, full sun, and moderate foot traffic from students, staff, faculty, and visitors (Dudley &amp; Terryberry, 2026).</div>
  </div>
</div>
{foot(2,'Joseph')}"""))

# 3 Goals (Joseph)
def obj(n, text):
    return f'<div class="card" style="display:flex;gap:18px;align-items:center;margin-bottom:16px;padding:16px 22px;"><div style="min-width:54px;height:54px;border-radius:50%;background:{G2};color:#fff;font-size:28px;font-weight:800;display:flex;align-items:center;justify-content:center;">{n}</div><div class="t22">{text}</div></div>'
slides.append(slide(bar("Our Project and Goals", "Test native groundcovers on real campus ground and share what we learn") + f"""
<div class="body">
  <div style="display:flex;gap:34px;">
    <div style="width:380px;">
      <div class="lbl">The problem</div>
      <div class="t22" style="margin-top:6px;">Frequent mowing uses time and resources and leaves little for pollinators.</div>
      <div class="lbl" style="margin-top:22px;">Our answer</div>
      <div class="t22" style="margin-top:6px;">Plant seven native species side by side near the helipad and learn which ones establish, spread, and need the least care.</div>
      <div class="lbl" style="margin-top:22px;">Who we worked with</div>
      <div class="t20" style="margin-top:6px;">Dr. Susan Dudley as our Community Project Champion, with Nature @ McMaster and Facility Services.</div>
    </div>
    <div style="flex:1;">
      <div class="lbl" style="margin-bottom:10px;">Our three objectives</div>
      {obj(1,'Identify six suitable native groundcover species through research by October 30, 2026.')}
      {obj(2,'Assess three McMaster campus green spaces for potential native groundcover suitability by November 28, 2026.')}
      {obj(3,'Recommend three groundcover species and future monitoring strategies in a report by December 4, 2026.')}
    </div>
  </div>
</div>
{foot(3,'Joseph')}"""))

# 4 Site (Mehrshid)
chips = ''.join(f'<span class="chip">{c}</span>' for c in ['Sunlight','Soil conditions','Drainage','Slope','Foot traffic','Mowing practices'])
slides.append(slide(bar("Choosing the Helipad Site", "Three campus green spaces assessed, one chosen") + f"""
<div class="body">
  <div style="display:flex;gap:32px;">
    <div style="width:440px;">
      {img('site.jpg','height:205px;')}
      <div class="cap">Assessing campus green spaces on site</div>
      {img('map.jpg','height:250px;margin-top:10px;')}
      <div class="cap">Plot area marked on the helipad lawn (map data Google)</div>
    </div>
    <div style="flex:1;">
      <div class="lbl">How we compared the spaces</div>
      <div style="margin-top:10px;">{chips}</div>
      <div class="lbl" style="margin-top:20px;">Selected site McMaster helipad</div>
      <div style="display:flex;gap:16px;margin-top:12px;">
        <div class="card" style="flex:1;text-align:center;padding:16px 10px;"><div class="t22" style="font-weight:700;color:{G2};">Full sunlight</div></div>
        <div class="card" style="flex:1;text-align:center;padding:16px 10px;"><div class="t22" style="font-weight:700;color:{G2};">Clay soil</div></div>
        <div class="card" style="flex:1;text-align:center;padding:16px 10px;"><div class="t22" style="font-weight:700;color:{G2};">Moderate foot traffic</div></div>
      </div>
      <div class="card" style="margin-top:22px;background:{G1};color:#fff;">
        <div class="t22">The helipad gives us a demanding, realistic test for native groundcover on campus, where plants face the same conditions a real lawn replacement would.</div>
      </div>
    </div>
  </div>
</div>
{foot(4,'Mehrshid')}"""))

# 5 Design (Mehrshid)
CODE = {'Field pussytoes':'#8DBF8B','Hairy beardtongue':'#B795C9','Wild strawberry':'#E27D7D','Calico aster':'#A9B8E8','Yarrow':'#F1DE8A','Muhlenberg’s sedge':'#7FB5A8','Golden sedge':'#E8B56B'}
B1 = ['Field pussytoes','Hairy beardtongue','Wild strawberry','Calico aster','Yarrow','Muhlenberg’s sedge','Golden sedge']
B2 = ['Calico aster','Wild strawberry','Golden sedge','Yarrow','Muhlenberg’s sedge','Hairy beardtongue','Field pussytoes']
def row(names, start, label):
    cells = ''.join(f'<div style="flex:1;height:84px;background:{CODE[n]};border-right:2px solid #fff;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:4px;"><div style="font-size:15px;font-weight:700;color:{INK};">{start+i}</div><div style="font-size:15px;line-height:1.15;color:{INK};font-weight:600;">{n}</div></div>' for i, n in enumerate(names))
    return f'<div style="margin-bottom:12px;"><div class="lbl" style="margin-bottom:6px;">{label}</div><div style="display:flex;border-radius:10px;overflow:hidden;box-shadow:0 2px 8px rgba(18,58,38,.2);">{cells}</div></div>'
facts = ''.join(f'<div class="card" style="flex:1;padding:12px 14px;text-align:center;"><div style="font-size:30px;font-weight:800;color:{G2};">{a}</div><div style="font-size:16px;color:#4C5C52;">{b}</div></div>' for a, b in [('20 m²','one plot, 20 m long by 1 m wide'),('14','touching subplots'),('2','blocks of seven subplots'),('2','replicates of every species')])
slides.append(slide(bar("Our Experimental Design", "Seven native species, each planted twice in a random order") + f"""
<div class="body">
  {row(B1,1,'Block 1 subplots 1 to 7')}
  {row(B2,8,'Block 2 subplots 8 to 14')}
  <div style="display:flex;gap:14px;margin-top:6px;">{facts}</div>
  <div style="display:flex;gap:26px;margin-top:14px;align-items:flex-start;">
    <div style="width:140px;"><div class="photo" style="background-image:url(img/before.jpg);height:170px;"></div><div class="cap">Before planting</div></div>
    <div style="width:140px;"><div class="photo" style="background-image:url(img/after.jpg);height:170px;"></div><div class="cap">After planting</div></div>
    <div class="card" style="flex:1;height:196px;">
      <div class="lbl">Where it stands</div>
      <div class="t22" style="margin-top:6px;">Planting is complete at the helipad site. We documented the starting conditions before sowing, so spring results can be compared with day one. The design keeps seed counts, soil preparation, and care consistent across subplots so the comparison is fair.</div>
    </div>
  </div>
</div>
{foot(5,'Mehrshid')}"""))

# 6 Species (Marchelino)
SP = [('Field pussytoes','Antennaria neglecta','Native pussytoes'),('Hairy beardtongue','Penstemon hirsutus','Native flowering wildflower'),
      ('Wild strawberry','Fragaria virginiana','Spreads by runners, tolerates clay, spring flowers feed native bees'),
      ('Calico aster','Symphyotrichum lateriflorum','Late season flowers feed pollinators'),
      ('Yarrow','Achillea millefolium','Tolerates drought and well drained clay, supports bees and butterflies'),
      ('Muhlenberg’s sedge','Carex muehlenbergii','Native sedge'),('Golden sedge','Carex aurea','Native sedge')]
def spc(n, l, t):
    return f'<div class="card" style="width:268px;height:196px;border-top:8px solid {CODE[n]};padding:14px 16px;"><div style="font-size:23px;font-weight:800;color:{G1};line-height:1.1;">{n}</div><div style="font-size:16px;font-style:italic;color:#4C5C52;margin:3px 0 8px;">{l}</div><div class="t18">{t}</div></div>'
cards = ''.join(spc(*s) for s in SP)
cards += f'<div class="card" style="width:268px;height:196px;background:{G1};color:#fff;display:flex;flex-direction:column;justify-content:center;text-align:center;"><div style="font-size:54px;font-weight:800;color:{GOLD};line-height:1;">2×</div><div style="font-size:20px;margin-top:8px;line-height:1.3;">Every species planted in two subplots for a fairer comparison</div></div>'
slides.append(slide(bar("Seven Native Species, One Fair Test", "Chosen for campus conditions and tested one at a time") + f"""
<div class="body">
  <div style="display:flex;gap:30px;margin-bottom:16px;">
    <div style="flex:1;"><div class="lbl">What we looked for</div><div class="t20" style="margin-top:6px;">Native species that handle clay soil, full sun, and moderate foot traffic, need little or no mowing, and support native bees and other pollinators.</div></div>
    <div style="flex:1;"><div class="lbl">Why one species at a time</div><div class="t20" style="margin-top:6px;">Planting species on their own shows which ones establish, spread, and need the least care.</div></div>
  </div>
  <div style="display:flex;flex-wrap:wrap;gap:16px;">{cards}</div>
</div>
{foot(6,'Marchelino')}"""))

# 7 Seed prep (Marchelino)
SEEDS = [('Yarrow','1 packet of 400','400'),('Field pussytoes','2 packets of 150','300'),('Calico aster','2 packets of 125','250'),('Wild strawberry','4 packets of 50','200'),('Golden sedge','4 packets of 50','200'),('Muhlenberg’s sedge','2 packets of 100','200'),('Hairy beardtongue','1 packet of 200','200')]
trs = ''.join(f'<tr><td>{a}</td><td>{b}</td><td style="text-align:right;">{c}</td></tr>' for a, b, c in SEEDS)
slides.append(slide(bar("From Seed Packets to Subplots", "Careful counting kept every subplot comparable") + f"""
<div class="body">
  <div style="display:flex;gap:30px;">
    <div style="width:420px;">
      {img('seedcount.jpg','height:215px;')}
      <div class="cap">Seed counting and preparation before planting</div>
      {img('packet.jpg','height:215px;margin-top:12px;')}
      <div class="cap">Each bag labelled with its subplot and species code</div>
    </div>
    <div style="flex:1;">
      <table>
        <tr><th>Species</th><th>Packets received</th><th style="text-align:right;">Seeds</th></tr>
        {trs}
        <tr><td style="font-weight:800;background:{SAND};">Total</td><td style="font-weight:800;background:{SAND};">16 packets</td><td style="font-weight:800;text-align:right;background:{SAND};">1,750</td></tr>
      </table>
      <div class="t20" style="margin-top:16px;">Each species' seed was divided equally between its two subplots. Four species from our early shortlist were swapped for alternatives that suppliers could actually provide.</div>
    </div>
  </div>
</div>
{foot(7,'Marchelino')}"""))

# 8 Accomplishments (Hadar)
def tile(big, text):
    return f'<div class="card" style="flex:1;text-align:center;padding:18px 10px;"><div class="big" style="font-size:54px;">{big}</div><div style="font-size:17px;line-height:1.25;margin-top:8px;color:#34443A;">{text}</div></div>'
def result(n, head, text):
    return f'<div class="card" style="flex:1;border-top:8px solid {G3};"><div class="lbl">Objective {n}</div><div style="font-size:21px;font-weight:800;color:{G1};margin:6px 0;">{head}</div><div class="t18">{text}</div></div>'
slides.append(slide(bar("What We Accomplished", "Evidence from our work this term") + f"""
<div class="body">
  <div style="display:flex;gap:16px;">
    {tile('3','campus green spaces assessed')}{tile('7','native species selected')}{tile('14','subplots across 20 m²')}{tile('2','replicates of every species')}{tile('1,750','seeds counted and prepared')}
  </div>
  <div style="display:flex;gap:20px;margin-top:22px;">
    {result(1,'Beyond our goal','Seven species selected through research, one more than the six we aimed for.')}
    {result(2,'Done and planted','Three spaces assessed, the helipad chosen, and a 14 subplot trial planted.')}
    {result(3,'Ready for spring','Recommendations, a monitoring guide, and a blank data sheet prepared for the next team.')}
  </div>
  <div class="card" style="margin-top:22px;background:{G1};color:#fff;">
    <div class="t20">Why no growth numbers yet? The seed was sown for winter dormancy, so plants appear in spring. Our evidence this term is a documented, replicated trial built to produce fair comparisons between species.</div>
  </div>
</div>
{foot(8,'Hadar')}"""))

# 9 Challenges (Hadar)
slides.append(slide(bar("Challenges and Lessons", "What changed and what we would repeat") + f"""
<div class="body">
  <div style="display:flex;gap:30px;">
    <div style="flex:1;">
      <table>
        <tr><th>Challenge</th><th>Our response</th><th>Lesson</th></tr>
        <tr><td style="font-weight:700;">Bad weather</td><td>Rescheduled planting and kept seeds prepared</td><td>Build flexibility into the schedule</td></tr>
        <tr><td style="font-weight:700;">Seed availability</td><td>Used available substitute species</td><td>Check stock early and identify alternatives</td></tr>
        <tr><td style="font-weight:700;">Touching subplots</td><td>Record any spread across boundaries before removing overlaps</td><td>Plan for spread as well as survival</td></tr>
      </table>
      <div class="card" style="margin-top:20px;border-left:8px solid {GOLD};">
        <div class="lbl">What worked well</div>
        <div class="t22" style="margin-top:6px;">Preparing seeds in advance kept us ready when the planting date changed, and that flexibility is what let us finish planting.</div>
      </div>
    </div>
    <div style="width:330px;">
      {img('seedhands.jpg','height:260px;')}
      <div class="cap">Seeds were counted and bagged before planting day</div>
    </div>
  </div>
</div>
{foot(9,'Hadar')}"""))

# 10 Monitoring (Diya)
steps = [('Planting day','Baseline photos and planting record done'),('After winter','Survival check'),('Spring emergence','Measurements begin'),('First eight growing weeks','Checks every two weeks'),('Then monthly','Through the growing season')]
st = ''.join(f'<div style="flex:1;text-align:center;position:relative;"><div style="width:44px;height:44px;border-radius:50%;background:{G2 if i else GOLD};margin:0 auto;color:#fff;font-weight:800;font-size:22px;line-height:44px;">{i+1}</div><div style="font-size:19px;font-weight:800;color:{G1};margin-top:10px;">{a}</div><div style="font-size:17px;color:#34443A;margin-top:4px;">{b}</div></div>' for i, (a, b) in enumerate(steps))
slides.append(slide(bar("Keeping the Plot Measured and Maintained", "A clear plan the next team can follow") + f"""
<div class="body">
  <div style="position:relative;"><div style="position:absolute;left:8%;right:8%;top:22px;height:4px;background:{SAND};"></div><div style="display:flex;position:relative;">{st}</div></div>
  <div style="display:flex;gap:22px;margin-top:30px;">
    <div class="card" style="flex:1;height:250px;"><div class="lbl">What we record</div><div class="t20" style="margin-top:8px;">A top view photo from the same height and direction. Estimated cover of the target species and of bare ground. Results from both subplots averaged for each species.</div></div>
    <div class="card" style="flex:1;height:250px;"><div class="lbl">Effort we track</div><div class="t20" style="margin-top:8px;">Litres of water, minutes of weeding, mowing events, and foot traffic damage, so we learn which species need the least care.</div></div>
    <div class="card" style="flex:1;height:250px;"><div class="lbl">Care and handoff</div><div class="t20" style="margin-top:8px;">Water by soil moisture, with extra checks during germination and dry spells. A monitoring guide and a blank data sheet are ready for whoever takes over.</div></div>
  </div>
</div>
{foot(10,'Diya')}"""))

# 11 Call to action (Diya)
def ask(who, text):
    return f'<div class="card" style="flex:1;border-top:8px solid {GOLD};"><div class="lbl" style="color:{G2};">{who}</div><div class="t20" style="margin-top:8px;">{text}</div></div>'
slides.append(slide(bar("How You Can Help This Grow", "Four realistic next steps") + f"""
<div class="body">
  <div style="display:flex;gap:18px;">
    {ask('Dr. Dudley and Nature @ McMaster','Name a monitoring lead for spring 2027 and agree watering and mowing rules for the plot with grounds staff.')}
    {ask('Facility Services','Keep mowers, snow piles, and salt off the plot until spring.')}
    {ask('Future SUSTAIN groups and thesis students','Adopt the plot, use our guide and blank data sheet, and carry the data through a full growing season.')}
    {ask('You and your classmates','Walk around the plot, share what you learned today, and join a spring monitoring visit.')}
  </div>
  <div class="card" style="margin-top:26px;background:{G1};color:#fff;">
    <div class="lbl" style="color:#9ED6AB;">Our proposal for what comes next</div>
    <div class="t22" style="margin-top:6px;">If the best performing species cover ground with the least watering and weeding, expand them to a second campus space.</div>
  </div>
  <div style="margin-top:26px;font-size:34px;font-weight:800;color:{G2};text-align:center;">Help us find out which natives can replace the mower.</div>
</div>
{foot(11,'Diya')}"""))

# 12 Team and references
team = [('Joseph DeGiorgi','Literature review and presentation sequence'),('Hadar Al-Ali','Plot map, labels, partner coordination, and final report'),('Marchelino Toma','Species evaluation, seed sourcing, and quantities'),('Mehrshid Abdoli','Site assessments, planting, and maintenance plan'),('Diya Jain','Baseline records, recommendations, and monitoring guide')]
tm = ''.join(f'<div style="margin-bottom:10px;"><span style="font-weight:800;color:{G1};font-size:20px;">{a}</span><br><span style="font-size:17px;color:#34443A;">{b}</span></div>' for a, b in team)
refs = [
 'Dudley, S., &amp; Terryberry, W. (2026). <i>Exploring native groundcover alternatives to traditional turf grass at McMaster University</i> [Project description]. SUSTAIN 3S03, McMaster University.',
 'Lerman, S. B., Contosta, A. R., Milam, J., &amp; Bang, C. (2018). To mow or to mow less: Lawn mowing frequency affects bee abundance and diversity in suburban yards. <i>Biological Conservation, 221</i>, 160–174. https://doi.org/10.1016/j.biocon.2018.01.025',
 'Milesi, C., Running, S. W., Elvidge, C. D., Dietz, J. B., Tuttle, B. T., &amp; Nemani, R. R. (2005). Mapping and modeling the biogeochemical cycling of turf grasses in the United States. <i>Environmental Management, 36</i>(3), 426–438. https://doi.org/10.1007/s00267-004-0316-2',
 'Wastian, L., Unterweger, P. A., &amp; Betz, O. (2016). Influence of the reduction of urban lawn mowing on wild bee diversity (Hymenoptera, Apoidea). <i>Journal of Hymenoptera Research, 49</i>, 51–63. https://doi.org/10.3897/JHR.49.7929']
rf = ''.join(f'<p style="font-size:14px;line-height:1.3;margin-bottom:8px;padding-left:24px;text-indent:-24px;color:#34443A;">{r}</p>' for r in refs)
slides.append(slide(bar("Thank You", "Our team, our partners, and our sources") + f"""
<div class="body">
  <div style="display:flex;gap:40px;">
    <div style="width:440px;">
      <div class="lbl" style="margin-bottom:10px;">Our team</div>
      {tm}
      <div class="lbl" style="margin:16px 0 6px;">With thanks to</div>
      <div class="t18">Dr. Susan Dudley, Nature @ McMaster, Facility Services, and the SUSTAIN 3S03 instructional team. Photos are our own. Map data Google.</div>
    </div>
    <div style="flex:1;">
      <div class="lbl" style="margin-bottom:10px;">References</div>
      {rf}
    </div>
  </div>
</div>
{foot(12,'')}"""))

html = f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Native Groundcover Showcase</title><style>{CSS}</style></head><body>{"".join(slides)}</body></html>'
open(OUT, 'w', encoding='utf-8').write(html)
print("saved", OUT, len(slides), "slides")
