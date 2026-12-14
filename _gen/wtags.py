# Tipo de cada ficha de vino (para los filtros de enoturismo). Solo lo comprobado en la web
# de cada bodega o en su ficha de Google (diciembre de 2026).
WTAGS = {
 'familia-torres-centre-de-visites-mas-la-plana': ['w-centro', 'w-visita', 'w-rest', 'w-tienda'],
 'familia-torres-restaurant-el-celleret': ['w-rest'],
 'familia-torres-seu': ['w-sede'],
 'celler-pinord-oficina-i-botiga': ['w-sede', 'w-tienda'],
 'pares-balta': ['w-visita', 'w-tienda'],
 'cava-rovellats': ['w-visita'],
 'cellers-maset': ['w-tienda'],
 'finca-viladellops': ['w-visita', 'w-tienda', 'w-aloj'],
 'cantina-viladellops-hnos-alonso': ['w-rest'],
 'cava-jane-santacana': ['w-visita'],
 'cavas-hill': ['w-visita', 'w-tienda'],
 'caves-miquel-pons': ['w-visita'],
 'ferre-i-catasus': ['w-visita', 'w-rest'],
 'loxarel': ['w-visita'],
 'giro-ribot': ['w-visita'],
 'giro-del-gorner': ['w-tienda'],
 'vinateria-inzolia': ['w-tienda'],
 'cavas-alsinac': ['w-tienda'],
 'enoteca-la-central': ['w-tienda'],
 'cava-hotel-mastinell': ['w-aloj'],
 'cal-roig-hotel-rural': ['w-aloj'],
}
WLAB = [
 ('w-visita', ('Bodega visitable', 'Celler visitable', 'Winery open to visitors')),
 ('w-centro', ('Centro de visitantes', 'Centre de visitants', 'Visitor centre')),
 ('w-rest', ('Restaurante', 'Restaurant', 'Restaurant')),
 ('w-tienda', ('Tienda', 'Botiga', 'Shop')),
 ('w-aloj', ('Alojamiento enoturístico', 'Allotjament enoturístic', 'Wine stay')),
 ('w-sede', ('Sede u oficina (sin visitas)', 'Seu o oficina (sense visites)', 'Head office (no visits)')),
]
