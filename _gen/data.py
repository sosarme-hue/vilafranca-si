import os,re,json,unicodedata,sys
sys.path.insert(0,os.path.dirname(__file__))
from vtypes import T
import os
GEN=os.path.dirname(os.path.abspath(__file__)); G=GEN+'/g'
def slug(s):
    s=unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()
    s=re.sub(r'[^a-z0-9]+','-',s).strip('-')
    return s[:60].strip('-')
# subcategories: key -> (section, es, ca, en)
SUB={
'rest':('comer','Restaurantes','Restaurants','Restaurants'),
'cat':('comer','Cocina catalana y mediterránea','Cuina catalana i mediterrània','Catalan & Mediterranean'),
'tapas':('comer','Tapas y vermut','Tapes i vermut','Tapas & vermouth'),
'pizza':('comer','Pizzerías e italianos','Pizzeries i italians','Pizza & Italian'),
'intl':('comer','Internacional','Internacional','International'),
'fast':('comer','Comida rápida y para llevar','Menjar ràpid i per emportar','Fast food & takeaway'),
'cafe':('comer','Cafés y desayunos','Cafès i esmorzars','Cafés & breakfast'),
'bar':('comer','Bares y copas','Bars i copes','Bars & drinks'),
'hotel':('dormir','Hoteles','Hotels','Hotels'),
'hostal':('dormir','Pensiones y hostales','Pensions i hostals','Guest houses & hostels'),
'rural':('dormir','Campings y apartamentos','Càmpings i apartaments','Campsites & apartments'),
'oci':('vino','Parques temáticos y ocio','Parcs temàtics i lleure','Theme parks & leisure'),
'nautic':('vino','Mar, barcos y deportes náuticos','Mar, vaixells i esports nàutics','Sea, boats & water sports'),
'food':('comprar','Alimentación','Alimentació','Food shops'),
'fornpa':('comprar','Panaderías y pastelerías','Forns i pastisseries','Bakeries & pastry shops'),
'moda':('comprar','Moda y calzado','Moda i calçat','Fashion & shoes'),
'joies':('comprar','Joyerías','Joieries','Jewellers'),
'regal':('comprar','Libros, regalos y flores','Llibres, regals i flors','Books, gifts & flowers'),
'llar':('comprar','Hogar y ferretería','Llar i ferreteria','Home & hardware'),
'tec':('comprar','Telefonía e informática','Telefonia i informàtica','Phones & computers'),
'estanc':('comprar','Estancos','Estancs','Tobacconists'),
'bell':('comprar','Belleza y peluquería','Bellesa i perruqueria','Beauty & hairdressers'),
'esport':('comprar','Deporte y gimnasios','Esport i gimnasos','Sport & gyms'),
'edu':('comprar','Academias y autoescuelas','Acadèmies i autoescoles','Schools & driving schools'),
'pro':('comprar','Profesionales','Professionals','Professional services'),
'immo':('comprar','Inmobiliarias','Immobiliàries','Estate agents'),
'motor':('comprar','Motor y talleres','Motor i tallers','Cars & garages'),
'farm':('salud','Farmacias','Farmàcies','Pharmacies'),
'dent':('salud','Dentistas','Dentistes','Dentists'),
'fisio':('salud','Fisioterapia y podología','Fisioteràpia i podologia','Physio & podiatry'),
'psico':('salud','Psicología','Psicologia','Psychology'),
'optic':('salud','Ópticas','Òptiques','Opticians'),
'vet':('salud','Veterinarios','Veterinaris','Vets'),
'clinic':('salud','Clínicas y centros médicos','Clíniques i centres mèdics','Clinics & medical centres'),
'cult':('visitar','Museos y cultura','Museus i cultura','Museums & culture'),
'publ':('salud','Sanidad pública','Sanitat pública','Public health care'),
'mercat':('comprar','Mercados','Mercats','Markets'),
'park':('comprar','Aparcamientos','Aparcaments','Car parks'),
'reform':('comprar','Construcción y reformas','Construcció i reformes','Building & renovations'),
'admfinc':('comprar','Administradores de fincas','Administradors de finques','Property managers'),
'gestor':('comprar','Gestorías y asesorías','Gestories i assessories','Accountants & advisers'),
'electr':('comprar','Electricistas y fontaneros','Electricistes i lampistes','Electricians & plumbers'),
'neteja':('comprar','Limpieza y mantenimiento','Neteja i manteniment','Cleaning & maintenance'),
'jardi':('comprar','Jardinería y piscinas','Jardineria i piscines','Gardening & pools'),
'advoc':('comprar','Abogados y notarías','Advocats i notaries','Lawyers & notaries'),
}
def classify(fn,cats,name):
    c=cats.lower(); p=cats.split(';')[0]
    if fn=='restaurant' or fn=='bar':
        if 'pizza' in c or 'italian' in c: return 'pizza'
        if any(x in c for x in ('japanese','sushi','ramen','indian','chinese','argentin','colombian','latin','mexican','moroccan','halal','kebab','basque')): return 'intl'
        if any(x in c for x in ('fast food','hamburger','takeout','sandwich')): return 'fast'
        if 'tapas' in c or 'vermouth' in c: return 'tapas'
        if 'catalan' in c or 'mediterranean' in c: return 'cat'
        if p in ('Cafe','Cafeteria','Coffee shop') or 'ice cream' in c: return 'cafe'
        if p in ('Bar','Cocktail bar','Wine bar','Bar & grill') and fn=='bar': return 'bar'
        if 'wine' in c and fn=='bar': return 'vinoteca'
        return 'rest' if fn=='restaurant' else 'bar'
    if fn=='hotel':
        if p in ('Hostel','Guest house'): return 'hostal'
        if any(x in p for x in ('Campground','Holiday','Apartment')): return 'rural'
        return 'hotel'
    if fn=='winery':
        if p in ('Wine store',) : return 'vinoteca'
        if p in ('Restaurant',): return 'bodega'
        return 'bodega'
    if fn=='food':
        if p in ('Bakery','Pastry shop','Ice cream shop'): return 'fornpa'
        return 'food'
    if fn=='health':
        if 'pharm' in c: return 'farm'
        if 'dent' in c: return 'dent'
        if p in ('Physical therapist','Physical therapy clinic','Podiatrist'): return 'fisio'
        if 'psych' in c: return 'psico'
        if 'optic' in c: return 'optic'
        if 'veterin' in c or 'animal' in c: return 'vet'
        return 'clinic'
    if fn=='beauty':
        if p in ('Yoga studio',): return 'esport'
        return 'bell'
    if fn=='shop':
        if any(x in p for x in ('Clothing','Shoe','Lingerie','Children')) and 'repair' not in c: return 'moda'
        if 'Jewel' in p: return 'joies'
        if p in ('Book store','Comic book store','Gift shop','Florist','Candle store','Print shop','Toy store'): return 'regal'
        if p in ('Sporting goods store',): return 'esport'
        if p in ('Tobacco shop',): return 'estanc'
        if p in ('Cell phone store','Computer store','Electronics store'): return 'tec'
        return 'llar'
    if fn=='sport': return 'esport'
    if fn=='edu': return 'edu'
    if fn=='pro':
        if p in ('Electrician',): return 'llar'
        return 'pro'
    if fn=='realestate': return 'immo'
    if fn=='car':
        if p in ('Moving service','HVAC contractor','Locksmith','Millwork shop','Bathroom remodeler','Electrician'): return 'llar'
        return 'motor'
    if fn=='misc':
        g=name
        if p=='Museum': return 'cult'
        if p=='Bicycle repair shop': return 'esport'
        if p=='Gas station': return 'motor'
        if p=='Tennis club': return 'esport'
    return 'pro'
ORDER=['restaurant','bar','hotel','food','health','beauty','shop','sport','edu','pro','realestate','car','serv','misc']
def load():
    items={};slugs=set()
    for fn in ORDER:
        for line in open(f'{G}/{fn}.txt',encoding='utf-8'):
            p=line.rstrip('\n').split('|')
            if len(p)<11: continue
            cid,name,cats,addr,tel,web,rat,votes,lat,lon,cl=p[:11]
            if cid in items: continue
            sub=classify(fn,cats,name)
            if fn=='serv' and len(p)>11: sub=p[11]
            if fn=='misc' and len(p)>11:
                g=p[11]
                if g=='oci':
                    sub='nautic' if any(k in cats.lower() for k in ('boat','water sports','marina','diving')) else 'oci'
                else: sub={'culture':'cult','sport':'esport','car':'motor'}.get(g,g)
            m=re.search(r', (43\d\d\d) (.+)$',addr)
            if m:
                street=addr[:m.start()]; cp=m.group(1); town=m.group(2)
            else:
                street,cp,town=addr,'43820','Calafell'
            s=slug(name); b=s; i=2
            while s in slugs: s=f'{b}-{i}'; i+=1
            slugs.add(s)
            items[cid]=dict(cid=cid,name=name,cats=cats.split(';'),type=cats.split(';')[0],street=street,cp=cp,town=town,
                tel=tel,web=web,rating=float(rat) if rat else None,votes=int(votes or 0),lat=float(lat),lon=float(lon),
                sub=sub,sec=SUB[sub][0],slug=s)
    return list(items.values())
if __name__=='__main__':
    L=load(); import collections
    print(len(L)); print(collections.Counter(x['sub'] for x in L))
    miss=collections.Counter(x['type'] for x in L if x['type'] not in T); print('sin traducir',miss)
    json.dump(L,open(GEN+'/fichas.json','w'),ensure_ascii=False,indent=0)
