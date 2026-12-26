"""Builds ro/index.html from index.html. Run it after every edit: python .github/ro.py
Stops with an error if an English phrase below is no longer in index.html."""
import pathlib
root = pathlib.Path(__file__).resolve().parent.parent
T = [
 ('<html lang="en">', '<html lang="ro">'),
 ('<title>Cetățuia 1928, an apartment in Brașov</title>', '<title>Cetățuia 1928, cazare în apartament în Brașov</title>'),
 ('A 1928 sanatorium in Brașov, now a home for travellers. 70 m² for up to four guests, ten minutes on foot from Piața Sfatului. Call 0784 662 349.',
  'Cazare în Brașov într-un fost sanatoriu din 1928. Apartament de 70 m² pentru cel mult patru oaspeți, la zece minute pe jos de Piața Sfatului. Sună la 0784 662 349.'),
 ('<link rel="canonical" href="https://cetatuia1928.ro/">', '<link rel="canonical" href="https://cetatuia1928.ro/ro/">'),
 ('<a class="lang" href="ro/" hreflang="ro" lang="ro">Română</a>', '<a class="lang" href="../" hreflang="en" lang="en">English</a>'),
 ('aria-label="Call 0784 662 349"', 'aria-label="Sună la 0784 662 349"'),
 ('The bedroom: a wide wooden bed with green and ochre cushions, a gilt mirror and herringbone parquet', 'Dormitorul: un pat lat din lemn cu perne verzi și ocru, o oglindă aurită și parchet în spic'),
 ('A sanatorium in Brașov.', 'Un sanatoriu în Brașov.'),
 ('Now a home for travellers.', 'Acum, casă pentru călători.'),
 ('The whole apartment is yours: 70 m² for up to four guests, on a quiet street at the foot of Cetățuia hill.', 'Tot apartamentul e al tău: 70 m² pentru cel mult patru oaspeți, pe o stradă liniștită de la poalele dealului Cetățuia.'),
 ('The bed seen in a gilt mirror leaning on the bedroom wall', 'Patul văzut într-o oglindă aurită, sprijinită de peretele dormitorului'),
 ('<h2>The bedroom</h2>', '<h2>Dormitorul</h2>'),
 ('A big, calm room with a very large bed, a TV and a wardrobe with space for everything you brought.', 'O cameră mare și liniștită, cu un pat foarte mare, televizor și un dulap în care încape tot ce ai adus.'),
 ('A walk through the apartment and into town', 'O plimbare prin apartament și până în oraș'),
 ('A record player on a Singer sewing table, with a green wall of shelves behind it', 'Un pick-up pe o masă de cusut Singer, cu un perete verde cu rafturi în spate'),
 ('The sofa under a reading lamp, with a framed print above it', 'Canapeaua sub o lampă de citit, cu un tablou deasupra'),
 ('A framed art nouveau print with the year 1928', 'Un afiș art nouveau înrămat, cu anul 1928'),
 ('<h2>The living room</h2>', '<h2>Livingul</h2>'),
 ('A record player on an old Singer sewing table, books on the shelves, and a sofa that folds out for two more.', 'Un pick-up pe o masă veche de cusut Singer, cărți pe rafturi și o canapea extensibilă pentru încă doi.'),
 ('The kitchen: a long wooden worktop, a round table and herringbone parquet', 'Bucătăria: un blat lung din lemn, o masă rotundă și parchet în spic'),
 ('The round dining table with white chairs', 'Masa rotundă cu scaune albe'),
 ('<h2>The kitchen</h2>', '<h2>Bucătăria</h2>'),
 ('Espresso machine, kettle, stove, microwave and a table to eat at. There is a washing machine for longer stays.', 'Espressor, fierbător, plită electrică, cuptor cu microunde și o masă la care să mănânci. Pentru șederi mai lungi ai și mașină de spălat.'),
 ('The bathroom, with a walk-in shower and a green washstand', 'Baia, cu duș walk-in și un lavoar verde'),
 ('The basin and a lit mirror', 'Chiuveta și o oglindă luminată'),
 ('<h2>The bathroom</h2>', '<h2>Baia</h2>'),
 ('A walk-in shower, plus a hair dryer and an iron.', 'Duș walk-in, uscător de păr și fier de călcat.'),
 ('The long balcony with a folding table and chairs, looking over rooftops to the hills', 'Balconul lung, cu masă și scaune pliante, cu vedere peste acoperișuri spre dealuri'),
 ('<h2>The balcony</h2>', '<h2>Balconul</h2>'),
 ('Your own, with Cetățuia hill beside you. Good for the first coffee and for the end of the day.', 'Doar al tău, cu dealul Cetățuia alături. Bun pentru prima cafea și pentru sfârșitul zilei.'),
 ('<h2>5 minutes on foot</h2>', '<h2>La 5 minute pe jos</h2>'),
 ('Nicolae Titulescu Park and the Ethnography Museum. Cafés, restaurants and a Lidl are close by, and so is the bus that goes straight to the Poiana Brașov slopes.', 'Parcul Nicolae Titulescu și Muzeul de Etnografie. Ai aproape cafenele, restaurante, un Lidl și autobuzul care merge direct la pârtiile din Poiana Brașov.'),
 ('<h2>10 minutes on foot</h2>', '<h2>La 10 minute pe jos</h2>'),
 ('Piața Sfatului, the Black Church and the rest of the Old Town, with Tâmpa above the roofs. Then home, where it is quiet at night.', 'Piața Sfatului, Biserica Neagră și restul centrului vechi, cu Tâmpa deasupra acoperișurilor. Apoi acasă, unde noaptea e liniște.'),
 ('<h2>Is it free?</h2>', '<h2>E liber?</h2>'),
 ('Send us your dates and we will tell you.', 'Trimite-ne datele și îți spunem.'),
 ('>Ask on WhatsApp<', '>Întreabă pe WhatsApp<'),
 ('>Earlier<', '>Înapoi<'), ('>Later<', '>Înainte<'),
 ('</i>Free<', '</i>Liber<'), ('</i>Taken<', '</i>Ocupat<'),
 ('<h2>To stay with us, call</h2>', '<h2>Ca să stai la noi, sună la</h2>'),
 ('Or write to us on <a', 'Sau scrie-ne pe <a'),
 ('Tell us your dates and how many of you are coming. From abroad, dial', 'Spune-ne datele și câți veniți. Din străinătate, formează'),
 ('Check-in is from 15:00, check-out by', 'Check-in de la 15:00, check-out până la'),
 ('>See it on Google Maps<', '>Vezi pe Google Maps<'),
 ("fetch('availability.json'", "fetch('../availability.json'"),
 ("'en-GB'", "'ro-RO'"),
 ("['Mo', 'Tu', 'We', 'Th', 'Fr', 'Sa', 'Su']", "['Lu', 'Ma', 'Mi', 'Jo', 'Vi', 'Sâ', 'Du']"),
 ("', taken' : ', free'", "', ocupat' : ', liber'"),
 ("`${say(from)} to ${say(to)}, ${n} ${n === 1 ? 'night' : 'nights'}. It looks free.`",
  "`${say(from)} – ${say(to)}, ${n === 1 ? 'o noapte' : n + (n % 100 > 0 && n % 100 < 20 ? ' nopți' : ' de nopți')}. Pare liber.`"),
 ('`Arriving ${say(from)}. Now choose the day you leave.` : \'Choose the day you arrive.\'', '`Sosești pe ${say(from)}. Alege acum ziua plecării.` : \'Alege ziua sosirii.\''),
 ('`Hello! Is Cetățuia 1928 free from ${say(from, full)} to ${say(to, full)}?`', '`Bună! E liber la Cetățuia 1928 de pe ${say(from, full)} până pe ${say(to, full)}?`'),
 ('`This calendar was last updated on ${say(updated)}, so please check with us.`', '`Calendarul a fost actualizat ultima dată pe ${say(updated)}, așa că verifică te rog cu noi.`'),
 ('`Updated ${say(updated)}. New bookings can take a few hours to appear, so we always confirm.`', '`Actualizat pe ${say(updated)}. Rezervările noi pot apărea după câteva ore, așa că îți confirmăm mereu.`'),
]
s = (root / 'index.html').read_text(encoding='utf-8')
for en, ro in T:
    assert s.count(en) == 1, f'found {s.count(en)} times: {en}'
    s = s.replace(en, ro)
s = s.replace('src="img/', 'src="../img/')
(root / 'ro').mkdir(exist_ok=True)
(root / 'ro/index.html').write_text(s, encoding='utf-8', newline='\n')
