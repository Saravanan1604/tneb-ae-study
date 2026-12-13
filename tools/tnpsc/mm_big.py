"""Big picture (அடிப்படை யோசனை) for each map, keyed by exact map title.
Each entry: (idea, always, special). always/special may be ''."""

BIG = {}

def B(title, idea, always='', special=''):
    BIG[title] = (idea, always, special)

B('Solenoid family: B = μ₀nI',
  'Current flux-ஐ உண்டாக்கும், flux energy-ஐ சேமிக்கும், L அந்த திறமையோட அளவு. ஒரு ampere எவ்வளவு flux-ஐ பிடிக்கும் என்பதே L (NΦ = LI).\n'
  'Pipe-ல கனமான தண்ணீர் திடீர்னு வேகம் மாறாது; அதே மாதிரி inductor current திடீர் மாற்றத்தை எதிர்க்கும் (e = L di/dt), ஓடும் current energy-ஐ வச்சிருக்கும் (W = ½LI²).\n'
  'MMF = NI தள்ளும், reluctance S = l/(μ₀μrA) தடுக்கும், flux ஓடும்: இது magnetic circuit-ன் Ohm\'s law, அதனால் L = N²/S.\n'
  'L பெரிதாக: அதிக turns, பெரிய A, குறைந்த l, iron core. Air, copper-க்கு μr ≈ 1; iron-ல் domains field-க்கு வரிசையாக நிற்பதால் μr பெரியது.\nகேள்வியில் μr கொடுத்தால் μ₀ உடன் பெருக்கு, இல்லைன்னா air core (μr = 1).',
  'Φ = BA, NΦ = LI, e = L di/dt, W = ½LI², MMF = NI, S = l/(μ₀μrA), L = N²/S: எந்த inductor-க்கும்.',
  'B = μ₀nI, L = μ₀μrN²A/l: நீண்ட solenoid-க்கு மட்டும்.')
