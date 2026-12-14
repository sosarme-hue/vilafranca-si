"""Enlaces a Worldwinepedia (apartado de vinos del Penedès)."""
from kit import band, h2, tiles


def t3(es, ca, en, lang): return {'es': es, 'ca': ca, 'en': en}[lang]

B = 'https://worldwinepedia.com'
# Worldwinepedia no tiene versión en catalán: el catalán enlaza a la castellana.
LINKS = [
    ('penedes', ('DO', 'DO', 'DO'), ('La DO Penedès', 'La DO Penedès', 'The Penedès DO'),
     ('/es/regiones/penedes/', '/en/regions/penedes/'),
     ('Zona, clima, suelos, variedades y estilos de los vinos del Penedès.',
      'Zona, clima, sòls, varietats i estils dels vins del Penedès.',
      'Area, climate, soils, grapes and styles of Penedès wines.')),
    ('cava', ('DO', 'DO', 'DO'), ('La DO Cava', 'La DO Cava', 'The Cava DO'),
     ('/es/regiones/cava/', '/en/regions/cava/'),
     ('El espumoso de método tradicional que tiene su corazón en Sant Sadurní d\'Anoia.',
      'L\'escumós de mètode tradicional que té el cor a Sant Sadurní d\'Anoia.',
      'The traditional-method sparkling wine centred on Sant Sadurní d\'Anoia.')),
    ('historia', ('Historia', 'Història', 'History'), ('Historia del cava', 'Història del cava', 'History of cava'),
     ('/es/aprender/historia-del-cava/', '/en/learn/historia-del-cava/'),
     ('De las primeras botellas de 1872 a la denominación de origen actual.',
      'De les primeres ampolles del 1872 a la denominació d\'origen actual.',
      'From the first bottles of 1872 to today\'s designation of origin.')),
    ('torres', ('Bodega', 'Celler', 'Winery'), ('Família Torres', 'Família Torres', 'Família Torres'),
     ('/es/bodegas/familia-torres/', '/en/wineries/familia-torres/'),
     ('Ficha de la bodega de Vilafranca y de sus vinos más conocidos.',
      'Fitxa del celler de Vilafranca i dels seus vins més coneguts.',
      'Profile of the Vilafranca winery and its best-known wines.')),
]


def url(key, lang):
    for k, _, _, u, _ in LINKS:
        if k == key:
            return B + (u[1] if lang == 'en' else u[0])


def box(lang, keys=None):
    T_ = lambda es, ca, en: t3(es, ca, en, lang)
    items = []
    for k, kick, tt, u, txt in LINKS:
        if keys and k not in keys:
            continue
        items.append((t3(*kick, lang), t3(*tt, lang), url(k, lang), t3(*txt, lang)))
    head = h2(T_('Los vinos del Penedès en Worldwinepedia', 'Els vins del Penedès a Worldwinepedia', 'Penedès wines on Worldwinepedia'))
    p = '<p>' + T_('Para saber más sobre las denominaciones, las variedades y las bodegas, consulta la enciclopedia del vino Worldwinepedia.',
                   'Per saber-ne més de les denominacions, les varietats i els cellers, consulta l\'enciclopèdia del vi Worldwinepedia (en castellà).',
                   'To learn more about the appellations, grapes and wineries, see the Worldwinepedia wine encyclopedia.') + '</p>'
    return band(head + p + tiles(items, four=len(items) == 4), soft=True)
