# Paper I · Part B – General Studies (degree standard, 75 questions).
NAME = 'General Studies'
Q = 75
SYL = ('General Science – Current Events – Geography of India – History and Culture of India – Indian Polity – Indian Economy – '
       'Indian National Movement – History, Culture, Heritage and Socio-Political Movements in Tamil Nadu (with Thirukkural) – '
       'Development Administration in Tamil Nadu')
HOW = ['75 questions at degree standard in Paper I Part B; with Aptitude they make the 150 marks that count for your rank.',
       'Tamil Nadu history, Thirukkural, polity and TN development administration carry the most marks – read the Samacheer (6th–12th) books for them.',
       'Most questions are “match the following”, “which statements are correct” or Assertion–Reason: cancel one wrong pair or statement and most options go.',
       'Current events come from the 12 months before the exam – keep a one-page monthly list.']
PART = {'a': 'General science', 'b': 'India – history, geography, polity, economy', 'c': 'Tamil Nadu', 'd': 'Current events'}
ORDER = ['a', 'b', 'c', 'd']

def W(what, hook, asks, idea=''):
    return dict(what=what, hook=hook, asks=asks, idea=idea)

T = [
 ('phy', 'a', 'Physics', 'General Science – Physics',
  W('Units, motion, force, light, electricity, heat and sound at school level.', 'Check the unit first: impulse = force × time (N s).',
    ['Unit of a quantity', 'Simple laws (Ohm, Newton, Archimedes)', 'Everyday applications'], 'Every SI unit can be built from kg, m, s, A – derive it, do not memorise it.'),
  [dict(name='Useful relations', f=['impulse = F·t = change in momentum (N s)', 'P = VI = I²R', 'density = mass / volume'], notes=[])]),
 ('chem', 'a', 'Chemistry', 'General Science – Chemistry',
  W('Acids and bases, elements, everyday chemicals, pollution chemistry.', 'Lewis acid = electron-pair ACCEPTOR (BF₃, AlCl₃, FeCl₃); Lewis base = DONOR (NH₃, PH₃).',
    ['Which is not a Lewis acid', 'Gases causing acid rain', 'Fuels and fertilisers'], 'Acid rain = oxides of Sulphur and Nitrogen (SOx, NOx).'),
  [dict(name='Quick facts', f=['pH < 7 acid, 7 neutral, > 7 base', 'acid rain: SO₂, NO₂', 'Lewis acid accepts an electron pair'], notes=[])]),
 ('bio', 'a', 'Biology, agriculture & environment', 'General Science – Life science, agriculture, environment',
  W('Cell, genetics, human body, plants, agriculture inputs, ecology.', 'Genetic code: triplet, degenerate, comma-less, universal, non-ambiguous.',
    ['Pesticide/fertiliser pairs', 'Venom types', 'National parks and livestock schemes'], 'Fungicides: Blitox, Captan, Tilt. Herbicides: Basalin, Dalapon, 2,4-D.'),
  [dict(name='Agro-chemicals', f=['Insecticides: Sevin, Malathion, Thiodan', 'Fungicides: Blitox, Captan, Tilt', 'Herbicides: Basalin, Dalapon'], notes=[])]),
 ('geo', 'b', 'Geography of India', 'Geography of India',
  W('Rivers, soils, climate, national parks, resources and transport of India.', 'Source states: Ganga – Uttarakhand, Ravi – Himachal, Chambal – MP, Mahanadi – Chhattisgarh.',
    ['River and origin', 'National park and state', 'City nicknames'], 'Learn every map fact as a pair: “place – state”.'),
  [dict(name='National parks', f=['Gir – Gujarat', 'Kaziranga – Assam', 'Periyar – Kerala', 'Mahatma Gandhi Marine – Andaman'], notes=[])]),
 ('hist', 'b', 'History & culture of India', 'History and Culture of India',
  W('Indus to Mughals and the British: rulers, books, art, society.', 'Make a timeline strip: Indus → Vedic → Mauryas → Guptas → Delhi Sultanate → Vijayanagar → Mughals.',
    ['Statements about a king', 'Arrange events in order', 'Books and authors'], 'For every ruler remember: capital, one book, one war, one officer.'),
  [dict(name='Anchor dates', f=['Indus: c. 2600–1900 BCE', 'Guptas: 4th–6th c. CE', 'Delhi Sultanate: 1206–1526', 'Vijayanagar: 1336–1646'], notes=[])]),
 ('inm', 'b', 'Indian national movement', 'Indian National Movement',
  W('1857 to 1947: organisations, acts, leaders, movements.', 'Acts in order: Press Act 1910 → Defence of India 1915 → Rowlatt 1919.',
    ['Founding year of a Sabha', 'Order of acts and events', 'Reformers and their societies'], 'Pair each reformer with one society: Dayanand – Arya Samaj, Blavatsky – Theosophical.'),
  [dict(name='Societies', f=['Arya Samaj – Dayanand (1875)', 'Theosophical Society – Blavatsky & Olcott (1875), HQ Adyar 1882', 'Ramakrishna Mission – Vivekananda (1897)'], notes=[])]),
 ('polity', 'b', 'Indian polity', 'Indian Polity',
  W('Constitution, Parliament, President, courts, amendments and rights.', 'Article numbers come in clusters: 52–78 Executive, 79–122 Parliament, 124–147 Supreme Court.',
    ['Article for a power', 'Year of an amendment', 'Statements about the Speaker or federation'], 'Keep a one-page list: article – power – one case.'),
  [dict(name='Key articles', f=['Art 3 – new states, boundaries (Parliament)', 'Art 111 – assent / veto', 'Art 257A – armed forces in states (42nd Amdt; repealed by 44th)'], notes=[]),
   dict(name='Amendments', f=['42nd (1976) – mini-constitution', '73rd – Panchayats, in force 24.4.1993', '104th – SC/ST seats extended, in force 25.1.2020'], notes=[])]),
 ('econ', 'b', 'Indian economy', 'Indian Economy',
  W('Planning, NITI Aayog, finance commissions, banking, schemes, land systems.', 'Repo rate ↓ → loans cheaper → bank lending ↑.',
    ['Finance Commission chairmen', 'NITI Aayog features', 'Land revenue systems', 'Fiscal policy for inflation'], 'In inflation, government spends less and taxes more (cuts subsidies).'),
  [dict(name='Finance Commissions', f=['1st K.C. Neogy', '4th P.V. Rajamannar', '10th K.C. Pant', '11th A.M. Khusro', '12th C. Rangarajan', '15th N.K. Singh', '16th Arvind Panagariya'], notes=[])]),
 ('tn', 'c', 'Tamil Nadu – history, culture & social movements', 'History, Culture, Heritage and Socio-Political Movements in Tamil Nadu',
  W('Sangam to modern TN: excavations, temples, Justice Party, Self-Respect movement, freedom fighters.', 'Journals: Kudi Arasu – Periyar (Self-Respect); Dravidan – Justice Party; Arivukkadal – Maraimalai Adigal.',
    ['Journal and movement pairs', 'Freedom fighters from TN', 'Excavation sites'], 'Learn TN by places: Keeladi, Kodumanal, Arikamedu, Adichanallur – who dug, when, what was found.'),
  [dict(name='TN anchors', f=['Vellore Mutiny – 10 July 1806', 'Madras Mahajana Sabha – 1884', 'Justice Party – 1916', 'Self-Respect Movement – 1925'], notes=[])]),
 ('kural', 'c', 'Thirukkural', 'Thirukkural – its relevance and teachings',
  W('Questions on the meaning of a Kural, Valluvar’s views, and scholars who praised it.', 'Valluvar rejects birth-based division: “பிறப்பொக்கும் எல்லா உயிர்க்கும்”.',
    ['Meaning of a word in a Kural', 'What Valluvar says is worse than poverty', 'Who praised the Kural'], 'Read the 1330 couplets’ chapter names: most questions are about Porutpal (wealth, fort, friendship).'),
  [dict(name='Praise', f=['G.U. Pope – English translation (1886)', 'Albert Schweitzer – “hardly any collection of maxims … so lofty”', 'Veeramamunivar – Latin translation'], notes=[])]),
 ('tnadm', 'c', 'Development administration in Tamil Nadu', 'Development Administration in Tamil Nadu',
  W('TN’s schemes, social justice, health, education, SDG rank and economy.', 'TN is a front-runner state in the SDG India Index and among the top in industry and health.',
    ['SDG index rank', 'Economic Survey figures', 'Welfare schemes and their year'], 'Keep the latest TN Economic Survey highlights on one card.'),
  [dict(name='Scheme years', f=['ICDS – 1975', 'National Policy for Children – 1974', 'Child Labour Policy – 1987', 'Mid-day meal (national) – 1995'], notes=[])]),
 ('curr', 'd', 'Current events', 'Current Events',
  W('Awards, sports, appointments, summits and court cases of the last year.', 'Learn by month: one line each – who, what, where.',
    ['Arjuna awardees and their games', 'Country joining NATO', 'Recent Supreme Court judgements'], ''),
  [dict(name='Recent anchors', f=['Sweden joined NATO – March 2024', 'Arjuna 2024: Annu Rani (athletics), Manisha Ramadass (para-badminton)'], notes=[])]),
]
