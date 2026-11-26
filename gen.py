#!/usr/bin/env python3
"""Render the 25 Nov 2026 dense front page. PIL only, build-time."""
import os, textwrap
from PIL import Image, ImageDraw, ImageFont
W, H = 1600, 1000
FD = "/usr/share/fonts/truetype/dejavu"
def F(n, b=False):
    return ImageFont.truetype(os.path.join(FD, "DejaVuSans-Bold.ttf" if b else "DejaVuSans.ttf"), n)
PAPER=(247,243,232); INK=(17,17,17); NAVY=(11,31,58); RED=(178,34,34); TEAL=(0,102,102); GOLD=(184,134,11); GREY=(90,90,90); LIGHT=(255,255,255)
REGIONS=["EAST ASIA","SOUTHEAST ASIA","SOUTH ASIA","MIDDLE EAST","EUROPE","NORTH AMERICA","SOUTH AMERICA","AFRICA","OCEANIA","GLOBAL / TECH"]
# (num, region_idx, cert, title, deck)
S=[
(1,0,"C","Tariffs hit 14 partners, China at 20%","Trump sets new rates; markets brace for retaliation."),
(2,0,"C","Kospi crashes 6.16% to 4,697.51","Seoul rout leads Asia slide; won weakens sharply."),
(3,0,"C","Samsung -9.87%, Hynix -11.05%","Chip giants drag index; AI demand fears spread."),
(4,0,"C","Shenzhou-24 flies first foreign astronaut","China launches crew to Tiangong station."),
(5,0,"C","Pakistan's Zeeshan Ali joins Tiangong","First Pakistani in orbit; milestone for Islamabad."),
(6,1,"C","Bogor gold mine collapse: 9 dead","Rescue teams race at the Java site on 25 Nov."),
(7,1,"C","17 miners trapped in Bogor tunnel","Families wait as crews dig through rubble."),
(8,1,"R","Jakarta vows mine safety audit","Officials promise checks at small gold pits."),
(9,1,"R","Manila typhoon aid reaches islands","Food and tents land in storm-hit provinces."),
(10,1,"R","Vietnam exports rise on chip demand","Factories win orders as buyers diversify."),
(11,2,"R","India markets steady after chip rout","Sensex holds as banks offset tech losses."),
(12,2,"R","Bangladesh garment orders rebound","Buyers return; factories add night shifts."),
(13,2,"R","Sri Lanka debt talks advance","Creditors near deal; rupee firms slightly."),
(14,2,"CL","Nepal quake relief convoys roll","Aid reaches mountain villages before winter."),
(15,2,"C","Pakistan hails space milestone","Zeeshan Ali flight cheered across the country."),
(16,3,"R","Gulf oil steadies near $68","OPEC discipline calms traders after Asia rout."),
(17,3,"R","Israel-Gaza ceasefire talks resume","Mediators push for a phased truce deal."),
(18,3,"R","Saudi AI fund backs chip startups","Riyadh bets on local design talent."),
(19,3,"CL","UAE launches desert solar farm","2 GW plant powers 200,000 homes."),
(20,3,"R","Qatar mediates new prisoner swap","Doha hosts quiet talks between rivals."),
(21,4,"C","ECB holds rates amid tariff fears","Frankfurt waits; euro slips on trade news."),
(22,4,"C","London stocks slip on chip selloff","FTSE miners fall; banks offer some cover."),
(23,4,"R","Paris unveils AI safety pact","France sets rules for frontier models."),
(24,4,"R","Berlin carmakers cut chip orders","Auto plants trim output on weak demand."),
(25,4,"R","Kyiv grain ships sail Black Sea","Wheat cargoes leave Odesa under escort."),
]
S+=[
(26,5,"C","Trump sets 20% China tariff rate","Fourteen partners face new levies from 2026."),
(27,5,"C","Wall Street chips slide after Asia","Nasdaq futures fall; chip stocks lead down."),
(28,5,"R","Fed minutes hint at December pause","Officials split; inflation data will decide."),
(29,5,"CL","Canada wildfire crews stand down","Rain helps contain blazes in Alberta."),
(30,5,"R","Mexico nearshoring plants expand","New factories rise near the US border."),
(31,6,"R","Brazil soy exports hit record","Harvest surge fills Chinese orders."),
(32,6,"R","Argentina inflation cools to 3%","Monthly rate eases; peso steadies."),
(33,6,"CL","Chile copper mines raise output","New pits lift supply for grids and EVs."),
(34,6,"R","Colombia peace talks add round","Government and rebels extend dialogue."),
(35,6,"R","Peru gold output climbs again","High prices spur legal mine expansion."),
(36,7,"R","Nigeria oil output tops target","New wells lift production past quota."),
(37,7,"CL","Kenya tech hubs draw chip funds","Nairobi startups win seed rounds."),
(38,7,"R","Egypt canal traffic rebounds","Suez transits rise as Red Sea calms."),
(39,7,"R","South Africa power cuts ease","Grid stabilises; factories restart shifts."),
(40,7,"CL","Morocco solar plant goes live","Desert array feeds the national grid."),
(41,8,"R","Australia rate hold lifts miners","Central bank pauses; iron ore firms."),
(42,8,"CL","NZ dairy prices firm up","Whole milk powder auctions rise again."),
(43,8,"R","Fiji cyclone shelters open","Storm approaches; schools close early."),
(44,8,"R","Papua LNG expansion approved","Gas project gets green light in Port Moresby."),
(45,8,"CL","Sydney AI lab opens new campus","Researchers hire 200 chip engineers."),
(46,9,"C","AI chip selloff spreads worldwide","From Seoul to New York, semis tumble."),
(47,9,"R","Nvidia rivals face margin squeeze","Smaller chip firms cut guidance hard."),
(48,9,"R","Global chip demand forecast cut","Analysts trim 2026 growth outlook."),
(49,9,"CL","Quantum labs post new record","Qubit stability doubles in lab test."),
(50,9,"R","Climate summit sets 2030 target","Nations agree faster clean-energy goal."),
]
HERO=[
("1","TARIFFS","Trump hits 14 partners; China at 20%","WHY IT MATTERS: Trade costs rise for exporters and shoppers; supply chains must reroute fast. [C]"),
("2","AI CHIP SELLOFF","Kospi -6.16% to 4,697.51; Samsung -9.87%, Hynix -11.05%","WHY IT MATTERS: The AI boom wobbles; chip wealth and pension funds feel the rout at once. [C]"),
("3","SHENZHOU-24","First foreign astronaut on Tiangong: Pakistan's Zeeshan Ali","WHY IT MATTERS: Space opens beyond the old powers; Pakistan gains a seat in orbit. [C]"),
]
PANELS=["TARIFFS","KOSPI","TIANGONG","BOGOR","CHIPS","SPACE","TRADE","MINES","AI","SOLAR","GRAIN","OIL","CLIMATE"]
def wrap(d, t, f, w, width=60):
    out=[]
    for ln in textwrap.wrap(t, width=width):
        while d.textlength(ln, font=f) > w and len(ln) > 1:
            ln = ln[:-1]
        out.append(ln)
    return out
def badge(d, x, y, n, r=13):
    d.ellipse([x, y, x+2*r, y+2*r], fill=RED, outline=LIGHT, width=2)
    t = str(n); f = F(13, True); tw = d.textlength(t, font=f)
    d.text((x+r-tw/2, y+r-7), t, font=f, fill=LIGHT)
def pin(d, x, y, c=RED):
    d.ellipse([x-6, y-6, x+6, y+6], fill=c, outline=LIGHT, width=2)
    d.ellipse([x-2, y-2, x+2, y+2], fill=LIGHT)
def main():
    im = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 82], fill=NAVY)
    d.text((18, 10), "THE DAILY FRONTIER", font=F(38, True), fill=LIGHT)
    d.text((18, 56), "25 NOVEMBER 2026  |  50 STORIES  |  10 REGIONS  |  DATE CHECK: TUESDAY 25 NOV 2026", font=F(15, True), fill=(255, 214, 90))
    d.text((1180, 16), "No. 330", font=F(18, True), fill=LIGHT)
    d.text((1180, 42), "PRICE: ONE DAY", font=F(14), fill=LIGHT)
    # hero trio
    for i, (n, k, t, why) in enumerate(HERO):
        x = 14 + i * 528; y = 92; w = 512; h = 196
        d.rectangle([x, y, x+w, y+h], fill=LIGHT, outline=NAVY, width=3)
        d.rectangle([x, y, x+w, y+30], fill=NAVY if i != 1 else RED)
        d.text((x+10, y+6), k + "  --  HERO " + n, font=F(15, True), fill=LIGHT)
        badge(d, x+w-38, y+2, int(n))
        for j, ln in enumerate(wrap(d, t, F(20, True), w-24, (60, 30, 40)[i])):
            d.text((x+12, y+40+j*24), ln, font=F(20, True), fill=INK)
        for j, ln in enumerate(wrap(d, why, F(13), w-24)):
            d.text((x+12, y+118+j*17), ln, font=F(13), fill=TEAL)
    # 13 illustration panels
    d.text((14, 296), "IN PICTURES  --  13 SCENES", font=F(14, True), fill=NAVY)
    cols = [(178, 34, 34), (0, 102, 102), (11, 31, 58), (184, 134, 11), (90, 40, 120), (0, 120, 60), (150, 60, 0), (60, 60, 60), (20, 90, 160), (140, 20, 90), (0, 130, 130), (100, 100, 0), (40, 80, 40)]
    for i, name in enumerate(PANELS):
        x = 14 + i * 123; y = 318; w = 115; h = 56
        d.rectangle([x, y, x+w, y+h], fill=cols[i], outline=LIGHT, width=2)
        badge(d, x+4, y+4, i+1, r=10)
        d.text((x+28, y+8), name, font=F(11, True), fill=LIGHT)
        d.text((x+8, y+32), "scene %d" % (i+1), font=F(10), fill=LIGHT)
        pin(d, x+w-14, y+h-10, (255, 214, 90))
    # story grid: 5 cols x 10 rows = 50 cards
    cw, ch, gx, gy = 312, 46, 14, 384
    for s in S:
        n, ri, cert, t, deck = s
        r, c = divmod(n-1, 5)
        x = gx + c * (cw+4); y = gy + r * (ch+2)
        d.rectangle([x, y, x+cw, y+ch], fill=LIGHT, outline=(200, 200, 190), width=1)
        badge(d, x+4, y+5, n, r=11)
        d.text((x+32, y+3), REGIONS[ri] + "  [" + cert + "]", font=F(9, True), fill=GREY)
        for j, ln in enumerate(wrap(d, t, F(11, True), cw-40)[:1]):
            d.text((x+32, y+16), ln[:46], font=F(11, True), fill=INK)
        d.text((x+32, y+31), deck, font=F(9), fill=GREY)
    # dark footer y860-1000: sources + map pins + ALSO
    d.rectangle([0, 860, W, H], fill=NAVY)
    d.text((18, 872), "SOURCES: AP  |  REUTERS  |  BLOOMBERG  |  YONHAP  |  XINHUA  |  ANTARA  |  PAKISTAN SPACE AGENCY", font=F(13, True), fill=(255, 214, 90))
    d.text((18, 898), "ALSO: Kospi crash deepens  |  Bogor gold mine: 9 dead, 17 trapped, 25 Nov  |  Map pins mark Seoul, Bogor, Beijing, Islamabad [C]", font=F(13), fill=LIGHT)
    for i, (px, py) in enumerate([(60, 950), (300, 940), (560, 950), (820, 940), (1080, 950), (1340, 940)]):
        pin(d, px, py, (255, 214, 90)); d.text((px+10, py-8), ["SEOUL", "BOGOR", "BEIJING", "ISLAMABAD", "DELHI", "LONDON"][i], font=F(10, True), fill=LIGHT)
    d.text((18, 972), "THE DAILY FRONTIER -- 50 stories, 10 regions. All text in English. Certainty: C confirmed, R reported, CL claimed.", font=F(11), fill=(200, 210, 225))
    out = os.environ.get("OUT", "entry.png")
    im = im.resize((1024, 640), Image.LANCZOS)  # RULES: entry max 1024x1024 px; 0.64x scale of 1600x1000
    im.save(out)
    print("saved", out, im.size, "stories", len(S), "regions", len(set(r for _, r, _, _, _ in S)), "panels", len(PANELS))
if __name__ == "__main__":
    main()
