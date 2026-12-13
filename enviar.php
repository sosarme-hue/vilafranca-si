<?php
// Formularios de vilafranca.si: envía el mensaje por correo y vuelve a la página con ?ok=1
// El destinatario se guarda en el servidor (public_html/vf-config.php), fuera del repositorio
$cfg = @include dirname(__DIR__) . '/vf-config.php';
$to = (is_array($cfg) && !empty($cfg['mail_to'])) ? $cfg['mail_to'] : 'info@vilafranca.si';
if ($_SERVER['REQUEST_METHOD'] !== 'POST' || !empty($_POST['web_hp'])) { header('Location: /'); exit; }
$tipo = preg_replace('/[^a-z]/', '', $_POST['tipo'] ?? 'contacto');
$lines = [];
foreach ($_POST as $k => $v) {
  if (in_array($k, ['web_hp'])) continue;
  $v = trim(substr(strip_tags((string)$v), 0, 4000));
  if ($v !== '') $lines[] = ucfirst($k) . ': ' . $v;
}
$from = filter_var($_POST['email'] ?? '', FILTER_VALIDATE_EMAIL);
$headers = "From: Vilafranca Si <no-reply@vilafranca.si>\r\nContent-Type: text/plain; charset=UTF-8\r\n";
if ($from) $headers .= "Reply-To: $from\r\n";
@mail($to, "=?UTF-8?B?" . base64_encode("[vilafranca.si] $tipo") . "?=", implode("\n", $lines), $headers);
$back = strtok($_SERVER['HTTP_REFERER'] ?? '/', '?#');
if (strpos($back, 'https://vilafranca.si/') !== 0) $back = '/';
header('Location: ' . $back . '?ok=1');
