<?php
// Farmacia de guardia en Vilafranca del Penedès.
// Fuente: localizador Farmaguia del Col·legi de Farmacèutics de Barcelona (farmaguia.net), consultado desde el servidor
// (mismo método que vilanova.si). Caché de 30 minutos fuera del repositorio; si falla, se usa el último dato bueno.
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: public, max-age=600');
date_default_timezone_set('Europe/Madrid');
$dir = dirname(__DIR__) . '/vf-cache';
if (!is_dir($dir)) @mkdir($dir, 0750, true);
$cache = $dir . '/guardia.json';
$last = $dir . '/guardia-last.json';
$dbg = isset($_GET['diag']);
if (!$dbg && is_file($cache) && time() - filemtime($cache) < 1800) { readfile($cache); exit; }
$diag = [];

function vf_get($url, $headers = []) {
  $ch = curl_init($url);
  curl_setopt_array($ch, [CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 12, CURLOPT_FOLLOWLOCATION => true,
    CURLOPT_USERAGENT => 'VilafrancaSi/1.0 (+https://vilafranca.si)', CURLOPT_HTTPHEADER => $headers]);
  global $diag;
  $b = curl_exec($ch); $code = curl_getinfo($ch, CURLINFO_HTTP_CODE); $diag[] = [parse_url($url, PHP_URL_PATH), $code, strlen((string)$b), curl_error($ch), substr((string)$b, 0, 120)]; curl_close($ch);
  return $code === 200 ? $b : null;
}
$mkf = $dir . '/mk.txt';
$mk = (is_file($mkf) && time() - filemtime($mkf) < 86400) ? trim(file_get_contents($mkf)) : '';
if (!$mk) {
  $js = vf_get('https://www.farmaguia.net/desktop/include/lang/lang.js?language=ca');
  if ($js && preg_match('/MagicKey"\]\s*=\s*"([a-f0-9]{16,64})"/i', $js, $m)) { $mk = $m[1]; @file_put_contents($mkf, $mk); }
}
$out = null;
if ($mk) {
  $q = http_build_query(['a' => 'posicio', 'lat' => '41.3463', 'lon' => '1.6997', 'r' => '6000', 'l' => '80', 't' => '1', 'mk' => $mk, 'i' => '', 'h' => date('Y-m-d H:i')]);
  $body = vf_get('https://www.farmaguia.net/desktop/data.html?' . $q, ['X-Requested-With: XMLHttpRequest', 'Accept: application/json']);
  $j = $body ? json_decode($body, true) : null;
  if (is_array($j) && isset($j['farmacias']) && is_array($j['farmacias'])) {
    $g = []; $open = [];
    foreach ($j['farmacias'] as $f) {
      if (stripos((string)($f['Adreca'] ?? ''), 'VILAFRANCA') === false) continue;
      $row = ['nom' => trim((string)$f['Nom']), 'adreca' => trim(preg_replace('/\s+/', ' ', (string)$f['Adreca'])), 'tel' => trim((string)($f['Telefon'] ?? '')),
              'horari' => trim((string)($f['Horari'] ?? '')), 'ara' => trim((string)($f['HorariS'] ?? '')), 'lat' => (float)$f['Latitud'], 'lng' => (float)$f['Longitud']];
      if ((string)($f['Guardia'] ?? '') === '1') $g[] = $row;
      elseif ((string)($f['Oberta'] ?? '') === '1') $open[] = $row;
    }
    $out = ['ts' => date('j/n/Y H:i'), 'guardia' => $g, 'abiertas' => $open];
  }
}
if ($out) { $s = json_encode($out, JSON_UNESCAPED_UNICODE); @file_put_contents($cache, $s); @file_put_contents($last, $s); echo $s; exit; }
if (is_file($last)) { $d = json_decode(file_get_contents($last), true); $d['stale'] = true; echo json_encode($d, JSON_UNESCAPED_UNICODE); exit; }
echo json_encode(['ts' => '', 'guardia' => [], 'abiertas' => [], 'error' => true] + ($dbg ? ['diag' => $diag, 'mk' => (bool)$mk] : []));
