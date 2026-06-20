# -*- coding: utf-8 -*-
import base64, os
A = "/home/user/claude-code-workspace/dog-bite-forensic/assets"
def img(name):
    p=f"{A}/{name}"
    with open(p,"rb") as f: b=base64.b64encode(f.read()).decode()
    ext="png" if name.endswith(".png") else "jpeg"
    return f"data:image/{ext};base64,{b}"

IM={n:img(f"ann_{n}.png") for n in ["env","elevator","lunge","pull","kids_elev","col_zoom","col_sniff","dogwalk","dog_id","injury"]}

def figure(name, title, body, cls=""):
    return f"""<figure class="fig {cls}">
      <img src="{IM[name]}" alt="{title}"/>
      <figcaption><b>{title}</b><span>{body}</span></figcaption>
    </figure>"""

CSS = """
@page { size: A4; margin: 14mm 12mm; }
* { box-sizing: border-box; }
html,body{ margin:0; padding:0; }
body{ font-family:'Rubik','Heebo','Noto Sans Hebrew',sans-serif; direction:rtl;
  color:#1c2430; background:#eef1f5; font-size:12.5px; line-height:1.65; }
.wrap{ max-width:980px; margin:0 auto; padding:0 0 40px; }
/* Masthead */
.mast{ background:linear-gradient(135deg,#0d1a2e 0%,#16294a 60%,#1f3a63 100%);
  color:#fff; padding:30px 30px 24px; border-radius:0 0 4px 4px; position:relative; overflow:hidden; }
.mast::after{ content:""; position:absolute; inset:0; background:
  repeating-linear-gradient(135deg,rgba(255,255,255,.03) 0 12px,transparent 12px 24px); }
.mast .kick{ letter-spacing:3px; font-size:11px; color:#7fa8e0; font-weight:700; }
.mast h1{ font-size:30px; margin:8px 0 4px; font-weight:800; line-height:1.2; }
.mast .sub{ color:#cdddf2; font-size:14px; }
.experts{ display:flex; flex-wrap:wrap; gap:8px; margin-top:16px; position:relative; z-index:1;}
.experts span{ background:rgba(255,255,255,.10); border:1px solid rgba(255,255,255,.18);
  padding:5px 11px; border-radius:30px; font-size:11px; }
.metabar{ display:grid; grid-template-columns:repeat(4,1fr); gap:1px; background:#cfd6e0;
  border:1px solid #cfd6e0; border-radius:6px; overflow:hidden; margin:18px 0 8px; }
.metabar div{ background:#fff; padding:10px 12px; }
.metabar .l{ font-size:10px; color:#7b8696; letter-spacing:.5px; }
.metabar .v{ font-size:13px; font-weight:700; color:#16294a; }
/* sections */
section{ background:#fff; border:1px solid #e1e6ee; border-radius:8px; padding:20px 22px;
  margin:16px 0; box-shadow:0 1px 2px rgba(20,40,80,.04); }
h2{ font-size:19px; margin:0 0 14px; padding-right:14px; border-right:5px solid #1f6fdd;
  color:#13233c; display:flex; align-items:center; gap:10px;}
h2 .num{ background:#1f6fdd; color:#fff; font-size:12px; padding:2px 9px; border-radius:20px; font-weight:700;}
h3{ font-size:14.5px; margin:18px 0 8px; color:#1f3a63; }
p{ margin:7px 0; }
.lead{ font-size:13.5px; color:#33425a; }
/* tables */
table{ width:100%; border-collapse:collapse; margin:10px 0; font-size:12px; }
th,td{ border:1px solid #e3e8f0; padding:7px 9px; text-align:right; vertical-align:top; }
th{ background:#13233c; color:#fff; font-weight:600; font-size:11.5px; }
tr:nth-child(even) td{ background:#f6f8fb; }
.tcenter td,.tcenter th{ text-align:center; }
/* chips */
.chip{ display:inline-block; padding:1px 8px; border-radius:20px; font-size:10.5px; font-weight:700; color:#fff; }
.c-hi{ background:#1f9d55; } .c-mid{ background:#d98300; } .c-lo{ background:#c23b3b; } .c-na{ background:#7b8696;}
/* callouts */
.call{ border-radius:7px; padding:13px 16px; margin:12px 0; font-size:12.5px; border:1px solid; }
.call b{ display:block; margin-bottom:3px; }
.warn{ background:#fff7ed; border-color:#f4c789; color:#7a4a08; }
.crit{ background:#fdecec; border-color:#f0a9a9; color:#8a1f1f; }
.info{ background:#eef4fe; border-color:#bcd4f5; color:#1c3c66; }
.ok{ background:#edf8f1; border-color:#a9dcbf; color:#15643a; }
/* verdict */
.verdict{ background:linear-gradient(135deg,#0d1a2e,#1f3a63); color:#eaf2ff; border-radius:8px;
  padding:18px 20px; margin:14px 0; }
.verdict h3{ color:#fff; margin:0 0 6px; font-size:15px; }
/* figures */
.gallery{ display:grid; grid-template-columns:1fr 1fr; gap:14px; margin:12px 0; }
.fig{ margin:0; border:1px solid #dde3ec; border-radius:8px; overflow:hidden; background:#0d1a2e; break-inside:avoid; }
.fig.full{ grid-column:1 / -1; }
.fig img{ width:100%; display:block; }
.fig figcaption{ padding:9px 12px; background:#13233c; color:#dfe8f5; font-size:11.5px; }
.fig figcaption b{ color:#fff; display:block; margin-bottom:2px; font-size:12px;}
.fig figcaption span{ color:#aebfd6; }
/* legend */
.legend{ display:flex; flex-wrap:wrap; gap:14px; font-size:11.5px; margin-top:6px; }
.legend i{ display:inline-block; width:13px; height:13px; border-radius:3px; margin-left:5px; vertical-align:-2px;}
/* probability bars */
.bars{ margin:10px 0; }
.bar{ display:grid; grid-template-columns:170px 1fr 44px; align-items:center; gap:10px; margin:6px 0; font-size:12px;}
.bar .track{ background:#eef1f5; border-radius:20px; height:16px; overflow:hidden; border:1px solid #e1e6ee;}
.bar .fill{ height:100%; border-radius:20px; }
/* chain */
.chain{ display:flex; flex-direction:column; gap:0; margin:8px 0; }
.step{ display:flex; gap:12px; align-items:flex-start; }
.step .dot{ flex:0 0 auto; width:26px; height:26px; border-radius:50%; background:#1f6fdd; color:#fff;
  font-weight:700; font-size:12px; display:flex; align-items:center; justify-content:center; }
.step .ln{ flex:0 0 auto; width:26px; display:flex; justify-content:center;}
.step .body{ padding:1px 0 16px; }
.connector{ width:2px; background:#c4d2e8; height:100%; min-height:14px; margin:2px auto; }
.notsup{ background:#fdecec; border:1px solid #f0a9a9; border-radius:7px; padding:10px 14px; margin-top:10px; }
.notsup li{ color:#8a1f1f; }
.small{ font-size:10.5px; color:#7b8696; }
.foot{ text-align:center; color:#7b8696; font-size:10.5px; margin-top:18px; padding:14px; border-top:1px solid #d8deea;}
ul{ margin:6px 0; padding-right:20px; } li{ margin:3px 0; }
.kpi{ display:grid; grid-template-columns:repeat(3,1fr); gap:10px; margin:10px 0;}
.kpi div{ background:#f6f8fb; border:1px solid #e3e8f0; border-radius:8px; padding:11px; text-align:center;}
.kpi .n{ font-size:20px; font-weight:800; color:#1f6fdd; } .kpi .t{ font-size:11px; color:#5a6577;}
.pagebreak{ }
tr,.call,.verdict,.kpi,.bars,.chain,.notsup,.metabar,h2{ break-inside:avoid; }
h2{ break-after:avoid; }
"""

def bar(label,pct,color):
    return f'<div class="bar"><div>{label}</div><div class="track"><div class="fill" style="width:{pct}%;background:{color}"></div></div><div><b>{pct}%</b></div></div>'

HTML=f"""<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8">
<title>דוח תחקיר פורנזי – אירוע מגע כלב/ילד</title><style>{CSS}</style></head>
<body><div class="wrap">

<div class="mast">
  <div class="kick">FORENSIC INCIDENT ANALYSIS · CONFIDENTIAL</div>
  <h1>דוח תחקיר פורנזי — אירוע מגע כלב / ילד</h1>
  <div class="sub">ניתוח מבוסס-ראיות מתוך שני סרטוני אבטחה + תיעוד פציעה · כל מסקנה מגובה בפריים</div>
  <div class="experts">
    <span>🅥 וטרינר עירוני</span><span>🅑 מומחה התנהגות כלבים</span>
    <span>🅕 חוקר אירועים פורנזי</span><span>🅡 מומחה ניהול סיכונים ובטיחות</span>
  </div>
</div>

<div class="metabar">
  <div><div class="l">תאריך האירוע</div><div class="v">16/06/2026</div></div>
  <div><div class="l">שעה (CCTV)</div><div class="v">14:06:40–14:07:25</div></div>
  <div><div class="l">מקום</div><div class="v">לובי מעליות, מבנה מגורים</div></div>
  <div><div class="l">מקורות</div><div class="v">2 מצלמות + תמונת פציעה</div></div>
</div>

<section>
  <h2><span class="num">●</span> מקרא צבעים לסימון הפריימים</h2>
  <div class="legend">
    <span><i style="background:#3EE36B"></i>מחזיק/ה (OWNER)</span>
    <span><i style="background:#FF7A00"></i>כלב (DOG)</span>
    <span><i style="background:#18C8FF"></i>ילד/ים (CHILD)</span>
    <span><i style="background:#FF3DBE"></i>רצועה (LEASH)</span>
    <span><i style="background:#FFD400"></i>סביבה / נקודה מתה</span>
    <span><i style="background:#FF4D4D"></i>נקודת עניין קריטית</span>
  </div>
  <div class="call warn" style="margin-top:14px">
    <b>⚠ הערה מתודולוגית מחייבת</b>
    שני הקבצים הם <b>צילום-מסך וידאו של נגן CCTV בטלפון</b> — לא ייצוא מקורי מהמערכת. לפיכך: ייתכנו דילוגי פריימים,
    אין מטא-דאטה מקורי, וה"זום"/"הילוך האיטי" שמופיעים הם פעולות של <b>המתעד</b> ולא ראיה עצמאית.
    האודיו הוא של החדר בו בוצע הצילום ואינו רלוונטי לסצנה. <b>חותמת הזמן 16/06/2026 14:06–14:07 (מצלמה 2) אמינה.</b>
    כל קביעה להלן נשענת אך ורק על הנראה בפועל; היכן שאיכות הצילום אינה מספקת — נכתב במפורש "לא ניתן לקבוע מהסרטון".
  </div>
</section>

<!-- 1 EXEC -->
<section>
  <h2><span class="num">1</span> Executive Summary</h2>
  <p class="lead">כלב <b>בינוני, שיער קצר, חום-בהיר, רצוע ברצועה ורודה ובשליטת המחזיקה לאורך כל האירוע</b>, התקרב/רחרח
  ילד שישב נמוך על הרצפה בטווח אפס. המחזיקה משכה את הכלב אחורה <b>תוך כ-1 שנייה</b>. הפציעה שטחית.
  רגע מגע השיניים עצמו אינו נראה ברזולוציה מספקת בשתי המצלמות.</p>
  <div class="kpi">
    <div><div class="n">~1 שנ'</div><div class="t">זמן תגובת המחזיקה</div></div>
    <div><div class="n">רצוע</div><div class="t">הכלב לאורך כל האירוע</div></div>
    <div><div class="n">שטחי</div><div class="t">אופי הפציעה (תמונה)</div></div>
  </div>
  <table class="tcenter">
    <tr><th>פריט</th><th>ממצא</th><th>Confidence</th></tr>
    <tr><td>תאריך / שעה / מקום</td><td>16/06/2026, ~14:06:40–14:07:25, לובי מעליות</td><td><span class="chip c-hi">95–98%</span></td></tr>
    <tr><td>בעל/ת הכלב</td><td>אישה, חולצה לבנה קצרה, ג'ינס קצר, כפכפים, שיער כהה ארוך</td><td><span class="chip c-hi">95%</span></td></tr>
    <tr><td>הכלב</td><td>בינוני, שיער קצר, חום-בהיר; <b>רצוע ברציפות</b></td><td><span class="chip c-hi">90%</span></td></tr>
    <tr><td>גזע הכלב</td><td>לא ניתן לקבוע מהסרטון</td><td><span class="chip c-na">—</span></td></tr>
    <tr><td>סוג המגע</td><td>ככל הנראה <b>ניפ / מגע שיניים שטחי</b>, לא נשיכת אחיזה</td><td><span class="chip c-mid">70%</span></td></tr>
    <tr><td>רגע המגע המדויק</td><td>לא ניתן לקבוע — מתרחש בפינה מתה / בטווח רחוק</td><td><span class="chip c-na">—</span></td></tr>
    <tr><td>"יציאה פתאומית ממעלית"</td><td><b>לא נצפתה</b> — הילד כבר ישב; דלת סגורה ברגע המגע</td><td><span class="chip c-mid">85%</span></td></tr>
    <tr><td>יוזמה תוקפנית מתוכננת</td><td><b>אין ראיה</b>; דפוס תואם תגובתי/חקרני בטווח קצר</td><td><span class="chip c-mid">בינוני</span></td></tr>
  </table>
  <div class="verdict"><h3>שורה תחתונה</h3>
  אירוע <b>מגע קצר ושטחי (ככל הנראה ניפ)</b> בין כלב רצוע ובשליטה לבין ילד שישב נמוך בטווח אפס,
  שהמחזיקה הגיבה אליו והרחיקה את הכלב תוך כ-1 שנייה. אין ראיה לתוקפנות יזומה, לנעילת לסת, או ליציאה פתאומית ממעלית.</div>
</section>

<!-- 2 ENV -->
<section class="pagebreak">
  <h2><span class="num">2</span> ניתוח סביבת האירוע</h2>
  {figure("env","זירת האירוע — לובי מעליות","שתי מעליות, שתי אדניות/עמודים החוסמים קו ראייה, יציאת חירום משמאל, ריצוף מלוטש מחזיר אור.")}
  <table>
    <tr><th>פרמטר</th><th>ממצא מהסרטון</th><th>Confidence</th></tr>
    <tr><td>רוחב המעבר</td><td>לובי פתוח, רחב יחסית (מספר מטרים בין המעליות לקיר ממול). <span class="small">מידה מספרית מדויקת — לא ניתן לקבוע ללא כיול מצלמה.</span></td><td><span class="chip c-mid">בינוני</span></td></tr>
    <tr><td>מרחקים בזמן המגע</td><td><b>טווח אפס</b> — הכלב והילד צמודים (פחות ממטר)</td><td><span class="chip c-hi">85%</span></td></tr>
    <tr><td>זוויות גישה</td><td>הילד במנח נמוך/יושב; הכלב מתקרב מהצד אופקית</td><td><span class="chip c-mid">בינוני</span></td></tr>
    <tr><td>נקודות עיוורות</td><td>הפינה השמאלית-תחתונה של מצלמה 2 + מאחורי האדניות/עמוד</td><td><span class="chip c-hi">90%</span></td></tr>
    <tr><td>תאורה</td><td>מצלמה 2 — תאורה טובה; מצלמה 1 — חשוכה משמעותית (חויירה דיגיטלית)</td><td><span class="chip c-hi">90%</span></td></tr>
    <tr><td>יציאה פתאומית ממעלית?</td><td><b>לא נצפתה</b>. דלתות סגורות בזמן המגע; הילד כבר ישב על הרצפה</td><td><span class="chip c-mid">85%</span></td></tr>
  </table>
  <div class="call info"><b>ℹ קו ראייה</b> האדניות/עמודים בלובי יוצרים חסימות ראייה חלקיות. הילד היה ממוקם נמוך ליד עמוד — מצב המקטין את הסבירות שהכלב "זיהה" אותו מבעוד מועד ומגדיל סיכון להפתעה הדדית בטווח קצר.</div>
</section>

<!-- 3 TIMELINE -->
<section>
  <h2><span class="num">3</span> Timeline מלא</h2>
  <p class="small">חותמות זמן ממצלמה 2 (אמינות). מצלמה 1 משמשת לאימות.</p>
  <table>
    <tr><th>זמן (CCTV)</th><th>אירוע</th><th>מצלמה</th><th>Conf.</th></tr>
    <tr><td>~14:06:20</td><td>האישה עם הכלב הרצוע בלובי; הכלב מסתובב לרגליה</td><td>2</td><td><span class="chip c-mid">90%</span></td></tr>
    <tr><td>14:06:40–52</td><td>האישה מול מעלית שמאל; ילד יושב על הרצפה ליד העמוד; הכלב על רצועה ורודה נע שמאלה-מטה</td><td>1+2</td><td><span class="chip c-mid">85%</span></td></tr>
    <tr><td>14:06:48–52</td><td>חיווי מעלית מתחלף (03→02→0); דלתות <b>סגורות</b></td><td>2</td><td><span class="chip c-mid">90%</span></td></tr>
    <tr><td><b>14:06:53</b></td><td><b>רגע התגובה</b> — האישה רוכנת בחדות שמאלה-מטה לעבר הכלב/הילד; המגע בפינה המתה</td><td>2</td><td><span class="chip c-mid">80%</span></td></tr>
    <tr><td>14:06:54</td><td>האישה מותחת את הרצועה ומושכת את הכלב שמאלה</td><td>2</td><td><span class="chip c-mid">90%</span></td></tr>
    <tr><td>14:06:55–57</td><td>האישה יוצאת שמאלה עם הכלב; הלובי מתרוקן</td><td>2</td><td><span class="chip c-mid">90%</span></td></tr>
    <tr><td>~14:07:03–07</td><td><b>קבוצת ילדים נפרדת</b> נכנסת למעלית (ללא כלב) — אירוע מאוחר ולא קשור</td><td>2</td><td><span class="chip c-hi">95%</span></td></tr>
  </table>
  <h3>טבלת פר-שנייה (חלון קריטי)</h3>
  <table class="tcenter">
    <tr><th>זמן</th><th>מיקום הכלב</th><th>מיקום הילד</th><th>מיקום המחזיקה</th><th>דלת</th><th>תנועה</th></tr>
    <tr><td>14:06:51</td><td>שמאל-תחתון, לפינה</td><td>יושב ליד העמוד</td><td>מול מעלית שמאל</td><td>סגורה</td><td>כלב←שמאל-מטה</td></tr>
    <tr><td>14:06:52</td><td>קצה פריים שמאל-תחתון</td><td><span class="chip c-na">לא ניתן לקבוע</span></td><td>רוכנת קדימה</td><td>סגורה</td><td>מתכנסים</td></tr>
    <tr><td>14:06:53</td><td>פינה מתה (מוסתר)</td><td><span class="chip c-na">לא ניתן לקבוע</span></td><td>רוכנת בחדות מטה</td><td>סגורה</td><td>מחווה מטה</td></tr>
    <tr><td>14:06:54</td><td>נמשך שמאלה</td><td><span class="chip c-na">לא ניתן לקבוע</span></td><td>מתקדמת שמאלה</td><td>סגורה</td><td>שמאלה</td></tr>
    <tr><td>14:06:55</td><td>יוצא שמאל הפריים</td><td><span class="chip c-na">לא ניתן לקבוע</span></td><td>יוצאת שמאל</td><td>סגורה</td><td>שמאלה</td></tr>
  </table>
  <div class="gallery">
    {figure("elevator","14:06:52 — לפני","הכלב הרצוע נע לפינה השמאלית-תחתונה; הרצועה הוורודה ביד המחזיקה.")}
    {figure("lunge","14:06:53 — רגע התגובה","המחזיקה רוכנת בחדות; נקודת המגע בפינה המתה (צהוב).")}
    {figure("pull","14:06:54 — אחרי","הרצועה נמתחת, הכלב מורחק שמאלה.")}
    {figure("kids_elev","14:07:03 — אירוע נפרד","קבוצת ילדים אחרת נכנסת למעלית, 10+ שניות מאוחר יותר, ללא כלב.")}
  </div>
</section>

<!-- 4 DOG -->
<section class="pagebreak">
  <h2><span class="num">4</span> ניתוח התנהגות הכלב</h2>
  <div class="gallery">
    {figure("dogwalk","זיהוי הכלב (CAM 1, 14:06:55)","בינוני, שיער קצר, חום-בהיר, רצוע ברצועה ורודה. ברקע — שני ילדים יושבים ליד העמוד.")}
    {figure("col_sniff","המגע בעמוד (CAM 1, זום)","הכלב מתקרב לילד הכורע בטווח אפס; המחזיקה צמודה ובשליטה.")}
  </div>
  <h3>מה שנראה בפועל</h3>
  <ul>
    <li>הכלב <b>רצוע ברציפות</b>; נע סביב רגלי המחזיקה.</li>
    <li>מתקרב ומרחרח ילד היושב נמוך ליד העמוד.</li>
    <li><b>לא</b> נראה דוהר/מזנק ממרחק; נמשך אחורה מיד לאחר המגע.</li>
  </ul>
  <h3>מה ש<u>לא</u> ניתן לקבוע (רזולוציה/מרחק/זווית)</h3>
  <table>
    <tr><th>סימן</th><th>קביעה</th></tr>
    <tr><td>תנוחת אוזניים</td><td><span class="chip c-na">לא ניתן לקבוע</span></td></tr>
    <tr><td>תנוחת זנב</td><td><span class="chip c-na">לא ניתן לקבוע</span></td></tr>
    <tr><td>מתח לסת / חשיפת שיניים / ליקוק שפתיים</td><td><span class="chip c-na">לא ניתן לקבוע</span></td></tr>
    <tr><td>כיוון מבט / קפיאה (freeze)</td><td><span class="chip c-na">לא ניתן לקבוע באמינות</span></td></tr>
    <tr><td>משיכת רצועה מצד הכלב לפני המגע</td><td><span class="chip c-na">לא ניתן לקבוע</span></td></tr>
  </table>
  <h3>דירוג הסתברות — אופי התגובה <span class="small">(אומדן משוקלל-ראיות; Confidence כולל נמוך-בינוני)</span></h3>
  <div class="bars">
    {bar("B · תגובת בהלה/סטארטל",30,"#1f6fdd")}
    {bar("A · תגובת פחד",20,"#3a86e0")}
    {bar("C · תגובת הגנה",15,"#5fa0e8")}
    {bar("E · משחק (escalation)",15,"#f0a23c")}
    {bar("D · טריטוריאליות",10,"#c9912f")}
    {bar("F · תוקפנות יזומה",10,"#c23b3b")}
  </div>
  <div class="call crit"><b>⚠ הסתייגות מחייבת</b> לא ניתן לקבוע <b>בוודאות גבוהה</b> קטגוריה דומיננטית יחידה מהסרטון. האחוזים הם שקלול ראיות נסיבתי בלבד (רצועה, ילד נמוך, מגע קצר, פציעה שטחית) — ולא קביעה ודאית.</div>
</section>

<!-- 5 CHILD -->
<section>
  <h2><span class="num">5</span> ניתוח התנהגות הילד</h2>
  {figure("col_zoom","מנח הילד (CAM 1, זום)","הילד יושב/כורע נמוך מאוד ליד העמוד — פנים בגובה הכלב, בטווח אפס.", "full")}
  <p><b>הגורם ההתנהגותי היחיד הניתן לצפייה:</b> הילד היה במנח נמוך מאוד, פנים-מול-פנים בגובה הכלב, בטווח אפס — גורם סיכון מוכר במגעי ילד-כלב. <b>לא נצפתה</b> פרובוקציה אקטיבית.</p>
  <table>
    <tr><th>פרמטר</th><th>קביעה</th></tr>
    <tr><td>מהירות הליכה / ריצה / קפיצה</td><td><span class="chip c-na">לא ניתן לקבוע</span></td></tr>
    <tr><td>שליחת יד / ניסיון ללטף</td><td><span class="chip c-na">לא ניתן לקבוע</span></td></tr>
    <tr><td>קשר עין ישיר עם הכלב</td><td><span class="chip c-na">לא ניתן לקבוע</span></td></tr>
    <tr><td>תנועה פתאומית לעבר הכלב</td><td><span class="chip c-na">לא ניתן לקבוע</span></td></tr>
    <tr><td>מנח גוף נמוך בטווח אפס</td><td><span class="chip c-hi">נצפה — כן</span></td></tr>
  </table>
</section>

<!-- 6 OWNER -->
<section>
  <h2><span class="num">6</span> ניתוח התנהגות המחזיקה</h2>
  <table>
    <tr><th>פרמטר</th><th>ממצא</th><th>Confidence</th></tr>
    <tr><td>אחיזת רצועה</td><td>רצועה ורודה אחוזה <b>ברציפות</b></td><td><span class="chip c-hi">90%</span></td></tr>
    <tr><td>אורך רצועה</td><td>קצרה-בינונית; הכלב בטווח זרוע</td><td><span class="chip c-mid">80%</span></td></tr>
    <tr><td>שליטה / מודעות</td><td>נכחה במרחק זרוע מהכלב ומהילד לאורך כל הזמן</td><td><span class="chip c-hi">85%</span></td></tr>
    <tr><td>זמן תגובה</td><td><b>~1 שנייה</b> — רכינה ומשיכה מיידית</td><td><span class="chip c-mid">80%</span></td></tr>
    <tr><td>הרחקה</td><td>משכה והובילה את הכלב מהמקום מיד</td><td><span class="chip c-hi">90%</span></td></tr>
    <tr><td>זמם / מחסום</td><td>לא נראה זמם</td><td><span class="chip c-hi">85%</span></td></tr>
    <tr><td>פקודות קוליות</td><td>לא ניתן לקבוע (אין אודיו שמיש)</td><td><span class="chip c-na">—</span></td></tr>
  </table>
  <div class="call ok"><b>✓ הערכה</b> המחזיקה שמרה על שליטה פיזית רציפה והגיבה במהירות גבוהה. לא נצפה רפיון/הסחת דעת ברגע הקריטי.</div>
</section>

<!-- 7 CONTACT -->
<section class="pagebreak">
  <h2><span class="num">7</span> Contact Analysis — ניתוח רגע המגע</h2>
  <div class="gallery">
    {figure("lunge","רגע התגובה (CAM 2, 14:06:53)","הרכינה החדה מעידה על מגע; נקודת המגע עצמה בפינה המתה.")}
    {figure("injury","תיעוד הפציעה (IMG_5093)","שני סימנים שטחיים בלבד; ללא פצע עמוק, ללא קרע רקמה, ללא סימני אחיזה.")}
  </div>
  <table class="tcenter">
    <tr><th>שאלה</th><th>תשובה</th><th>בסיס</th></tr>
    <tr><td>האם היה מגע?</td><td><b>כן (מוסק)</b></td><td>רכינת התגובה + תמונת הפציעה</td></tr>
    <tr><td>נשיכת אחיזה (bite-and-hold)?</td><td>לא (סביר שלא)</td><td>אין נעילה/גרירה; פצע שטחי</td></tr>
    <tr><td>ניפ (nip)?</td><td><b>כן, תרחיש מוביל</b></td><td>שני סימנים שטחיים</td></tr>
    <tr><td>שריטה בלבד?</td><td>אפשרי, לא ניתן לשלול</td><td>הסימנים מתאימים גם לשריטה</td></tr>
    <tr><td>נעילת לסת?</td><td>לא נראתה ראיה</td><td>—</td></tr>
    <tr><td>משיכה / גרירה של הנפגע?</td><td>לא נראתה</td><td>—</td></tr>
    <tr><td>משך המגע</td><td>קצר מאוד, ~&lt;1–2 שנ' (מוסק)</td><td>רצף התגובה</td></tr>
  </table>
  <div class="call crit"><b>⚠ קריטי</b> רגע מגע השיניים עצמו <b>אינו נראה בבירור בשום מצלמה</b> — מצלמה 2: פינה מתה שמאלית; מצלמה 1: מרחק/רזולוציה נמוכה. תמונת הפציעה תואמת <b>ניפ/מגע שטחי</b> ולא נשיכה עמוקה עם אחיזה.</div>
</section>

<!-- 8 ROOT CAUSE -->
<section>
  <h2><span class="num">8</span> Root Cause Analysis — שרשרת סיבתיות</h2>
  <div class="chain">
    <div class="step"><div class="dot">1</div><div class="body"><b>ילד ממוקם נמוך/יושב על הרצפה</b> ליד העמוד, בגובה הכלב.</div></div>
    <div class="step"><div class="ln"><div class="connector"></div></div><div class="body small">↓</div></div>
    <div class="step"><div class="dot">2</div><div class="body"><b>כלב רצוע</b> נע בטווח קצר ומתקרב/מרחרח את הילד.</div></div>
    <div class="step"><div class="ln"><div class="connector"></div></div><div class="body small">↓</div></div>
    <div class="step"><div class="dot">3</div><div class="body"><b>מגע</b> בגף הילד בטווח אפס.</div></div>
    <div class="step"><div class="ln"><div class="connector"></div></div><div class="body small">↓</div></div>
    <div class="step"><div class="dot">4</div><div class="body"><b>המחזיקה מושכת את הכלב אחורה תוך ~1 שנייה</b> ומפנה אותו מהמקום.</div></div>
  </div>
  <div class="notsup">
    <b>מה ש<u>לא</u> נתמך בסרטון:</b>
    <ul>
      <li><b>"יציאה פתאומית ממעלית"</b> — לא נצפתה. הילד כבר ישב; דלת סגורה ברגע המגע. כניסת הילדים למעלית (14:07) היא אירוע נפרד ומאוחר.</li>
      <li>דהירה / מארב של הכלב ממרחק — לא נצפתה.</li>
      <li>תנועה פתאומית של הילד כטריגר — לא ניתן לקבוע.</li>
    </ul>
  </div>
  <p><b>גורם תורם ראשי הניתן לצפייה:</b> קרבה קיצונית (טווח אפס) בין כלב רצוע לבין ילד במנח נמוך, במרחב לובי עם חסימות ראייה.</p>
</section>

<!-- 9 VET -->
<section>
  <h2><span class="num">9</span> חוות דעת וטרינר עירוני <span class="small">(התנהגותית בלבד — ללא היבט חוקי)</span></h2>
  <table>
    <tr><th>שאלה</th><th>הערכה מקצועית</th></tr>
    <tr><td>האם האירוע נראה יזום מצד הכלב?</td><td>לא נראית יוזמה תוקפנית/טורפת מתוכננת. דפוס תואם תגובה הקשרית בטווח קצר.</td></tr>
    <tr><td>האם תגובתי?</td><td>כן — תואם אירוע תגובתי/חקרני, לא ציד.</td></tr>
    <tr><td>סימנים להתנהגות מסוכנת כרונית?</td><td><b>לא ניתן לקבוע</b> — קליפ קצר בודד אינו מאפשר הערכת היסטוריה.</td></tr>
    <tr><td>סיכון גבוה לציבור?</td><td><b>לא ניתן לבסס מהקליפ בלבד.</b> אירוע בודד, רצוע ושטחי, אינו מספיק לקביעת מסוכנות ציבורית גבוהה.</td></tr>
    <tr><td>אירוע נקודתי?</td><td>עקבי עם אירוע הקשרי בודד, אך קליפ יחיד <b>אינו יכול להוכיח</b> סופית "חד-פעמיות".</td></tr>
  </table>
</section>

<!-- 10 CONFIDENCE -->
<section class="pagebreak">
  <h2><span class="num">10</span> Confidence &amp; Limitations</h2>
  <table class="tcenter">
    <tr><th>מסקנה</th><th>Confidence</th><th>ראיות תומכות</th><th>מגבלות</th></tr>
    <tr><td>תאריך/שעה/מקום</td><td><span class="chip c-hi">95–98%</span></td><td>חותמת CCTV</td><td>—</td></tr>
    <tr><td>כלב רצוע בשליטה</td><td><span class="chip c-hi">90%</span></td><td>רצועה ורודה נראית רציף</td><td>—</td></tr>
    <tr><td>תגובת מחזיקה ~1 שנ'</td><td><span class="chip c-mid">80%</span></td><td>רצף רכינה/משיכה</td><td>פינה מתה</td></tr>
    <tr><td>ניפ שטחי ולא אחיזה</td><td><span class="chip c-mid">70%</span></td><td>תמונת פציעה</td><td>רגע המגע לא נראה</td></tr>
    <tr><td>אין יציאת מעלית פתאומית</td><td><span class="chip c-mid">85%</span></td><td>דלת סגורה, ילד יושב</td><td>—</td></tr>
    <tr><td>קטגוריה התנהגותית דומיננטית</td><td><span class="chip c-lo">נמוך</span></td><td>נסיבתי</td><td>אין קריאת אותות גוף</td></tr>
  </table>
  <div class="call warn"><b>⚠ מגבלות-על</b>
  (1) צילום-מסך של נגן, לא מקור — אובדן פריימים אפשרי · (2) רזולוציה/תאורה נמוכות במצלמה 1 ·
  (3) רגע המגע בפינה מתה · (4) אין אודיו שמיש · (5) אותות גוף עדינים של הכלב אינם קריאים · (6) זהות/גיל הנפגע אינם ודאיים.</div>
</section>

<!-- 11 RISK -->
<section>
  <h2><span class="num">11</span> Risk Assessment</h2>
  <div class="kpi">
    <div><div class="n" style="color:#1f9d55">מפחית</div><div class="t">רצועה רציפה · נוכחות ותגובה מהירה · פציעה שטחית · ללא אחיזה</div></div>
    <div><div class="n" style="color:#d98300">נמוך–בינוני</div><div class="t">רמת הסיכון הכוללת (מהקליפ בלבד)</div></div>
    <div><div class="n" style="color:#c23b3b">מעלה</div><div class="t">טווח-אפס מול ילד נמוך · ללא זמם · מרחב צפוף</div></div>
  </div>
  <p class="small">הערכת הסיכון נגזרת מהקליפ הבודד ואינה מהווה הערכת מסוכנות מלאה של הכלב — לשם כך נדרשים היסטוריה, הערכה התנהגותית פרונטלית ובדיקה וטרינרית.</p>
</section>

<!-- 12 FINAL -->
<section>
  <h2><span class="num">12</span> Final Conclusion</h2>
  <div class="verdict">
    על בסיס הראיות הנראות בלבד, מדובר באירוע <b>מגע קצר ושטחי (ככל הנראה ניפ)</b> בין
    <b>כלב בינוני רצוע ובשליטת המחזיקה</b> לבין <b>ילד שישב נמוך על הרצפה בטווח אפס</b>,
    כאשר המחזיקה <b>הגיבה ומשכה את הכלב תוך כ-1 שנייה</b>.
    <br><br>
    <b>אין בסרטון ראיה לתוקפנות יזומה/טורפת, אין ראיה לנעילת לסת, ואין ראיה ל"יציאה פתאומית ממעלית".</b>
    רגע מגע השיניים המדויק והקטגוריה ההתנהגותית הדומיננטית <b>אינם ניתנים לקביעה בוודאות גבוהה</b> מאיכות הצילום.
    כל קביעה מעבר לכך תחרוג מהראיות.
  </div>
</section>

<div class="foot">
  הופק כתחקיר מבוסס-ראיות מתוך החומר שסופק בלבד (2 סרטונים + תמונת פציעה). אין במסמך זה ייעוץ משפטי או וטרינרי מחייב.<br>
  כל הפריימים חולצו מקבצי המקור; סימוני ההדגשה נוספו לצורך המחשה ואינם משנים את תוכן התמונה. · תאריך הפקה: 20/06/2026
</div>

</div></body></html>"""

# Fix BiDi reversal of numeric ranges in RTL context (wrap as LTR isolates)
for r in ["14:06:40–14:07:25","14:06:40–52","14:06:48–52","14:06:55–57",
          "14:07:03–07","95–98%","1–2"]:
    HTML=HTML.replace(r, f'<span dir="ltr">{r}</span>')

out_html="/home/user/claude-code-workspace/dog-bite-forensic/report.html"
open(out_html,"w",encoding="utf-8").write(HTML)
print("HTML bytes:", len(HTML))

from weasyprint import HTML as WP
WP(string=HTML).write_pdf("/home/user/claude-code-workspace/dog-bite-forensic/report.pdf")
print("PDF written")
