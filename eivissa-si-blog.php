<?php
/**
 * Plugin Name: Eivissa Sí – Blog
 * Description: Importa los artículos del blog de Eivissa Sí desde la carpeta blog-feed/ (desplegada desde GitHub) y los publica en es, ca y en con Polylang. Muestra los últimos artículos en la portada. Los artículos se acumulan: nunca se borran.
 * Version: 1.0.0
 * Author: Eivissa Sí
 * Text Domain: eivissa-si-blog
 */

if (!defined('ABSPATH')) exit;

define('ESIB_FEED_DIR', ABSPATH . 'blog-feed/posts');
define('ESIB_LANGS', ['es', 'ca', 'en']);

/* ---------- Programación de la sincronización ---------- */

register_activation_hook(__FILE__, function () {
    if (!wp_next_scheduled('esib_sync')) wp_schedule_event(time() + 60, 'hourly', 'esib_sync');
    update_option('esib_pending_sync', 1);
});
register_deactivation_hook(__FILE__, function () {
    wp_clear_scheduled_hook('esib_sync');
});
add_action('esib_sync', 'esib_sync');

// Tras activar (Polylang ya cargado) y, como red de seguridad, como mucho una vez cada 3 horas.
add_action('init', function () {
    if (get_option('esib_pending_sync') || !get_transient('esib_recent_check')) {
        set_transient('esib_recent_check', 1, 3 * HOUR_IN_SECONDS);
        delete_option('esib_pending_sync');
        if (!wp_next_scheduled('esib_sync')) wp_schedule_event(time() + 60, 'hourly', 'esib_sync');
        esib_sync();
    }
}, 99);

/* ---------- Categoría «Blog» por idioma ---------- */

function esib_category($lang) {
    $slug = $lang === 'es' ? 'blog' : 'blog-' . $lang;
    $term = get_term_by('slug', $slug, 'category');
    if ($term) return (int) $term->term_id;
    $r = wp_insert_term('Blog', 'category', ['slug' => $slug]);
    if (is_wp_error($r)) return 0;
    $id = (int) $r['term_id'];
    if (function_exists('pll_set_term_language')) {
        pll_set_term_language($id, $lang);
        $tr = [];
        foreach (ESIB_LANGS as $l) {
            $t = get_term_by('slug', $l === 'es' ? 'blog' : 'blog-' . $l, 'category');
            if ($t) $tr[$l] = (int) $t->term_id;
        }
        if (function_exists('pll_save_term_translations') && count($tr) > 1) pll_save_term_translations($tr);
    }
    return $id;
}

/* ---------- Formato del texto ---------- */

function esib_inline($s) {
    $s = esc_html($s);
    $s = preg_replace('/\*\*(.+?)\*\*/u', '<strong>$1</strong>', $s);
    $s = preg_replace_callback('/\[([^\]]+)\]\(([^)\s]+)\)/u', function ($m) {
        return '<a href="' . esc_url(html_entity_decode($m[2])) . '">' . $m[1] . '</a>';
    }, $s);
    return $s;
}

function esib_render($lines) {
    $out = '';
    $in_list = false;
    foreach ((array) $lines as $line) {
        $line = trim($line);
        if ($line === '') continue;
        if (strpos($line, '- ') === 0) {
            if (!$in_list) { $out .= "<!-- wp:list -->\n<ul class=\"wp-block-list\">"; $in_list = true; }
            $out .= '<li>' . esib_inline(substr($line, 2)) . '</li>';
            continue;
        }
        if ($in_list) { $out .= "</ul>\n<!-- /wp:list -->\n\n"; $in_list = false; }
        if (strpos($line, '## ') === 0) {
            $out .= "<!-- wp:heading -->\n<h2 class=\"wp-block-heading\">" . esib_inline(substr($line, 3)) . "</h2>\n<!-- /wp:heading -->\n\n";
        } else {
            $out .= "<!-- wp:paragraph -->\n<p>" . esib_inline($line) . "</p>\n<!-- /wp:paragraph -->\n\n";
        }
    }
    if ($in_list) $out .= "</ul>\n<!-- /wp:list -->\n\n";
    return $out;
}

/* ---------- Sincronización ---------- */

function esib_find($key) {
    $q = get_posts([
        'post_type' => 'post', 'post_status' => 'any', 'numberposts' => 1,
        'meta_key' => '_esib_key', 'meta_value' => $key, 'fields' => 'ids',
        'lang' => '', 'suppress_filters' => true,
    ]);
    return $q ? (int) $q[0] : 0;
}

function esib_sync() {
    if (!is_dir(ESIB_FEED_DIR)) return;
    if (get_transient('esib_lock')) return;
    set_transient('esib_lock', 1, 5 * MINUTE_IN_SECONDS);

    $files = glob(ESIB_FEED_DIR . '/*.json') ?: [];
    sort($files);
    foreach ($files as $file) {
        $raw = file_get_contents($file);
        $d = json_decode($raw, true);
        if (!is_array($d) || empty($d['slug']) || empty($d['date'])) continue;
        if (!preg_match('/^\d{4}-\d{2}-\d{2}$/', $d['date'])) continue;
        $hash = md5($raw);
        $status = (isset($d['status']) && $d['status'] === 'publish') ? 'publish' : 'draft';
        $ids = [];
        foreach (ESIB_LANGS as $lang) {
            if (empty($d['title'][$lang]) || empty($d['body'][$lang])) continue;
            $key = $d['slug'] . '|' . $lang;
            $id = esib_find($key);
            if ($id && get_post_meta($id, '_esib_hash', true) === $hash) { $ids[$lang] = $id; continue; }

            $content = esib_render($d['body'][$lang]);
            if (!empty($d['credit'])) {
                $content .= "<!-- wp:paragraph {\"fontSize\":\"small\"} -->\n<p class=\"has-small-font-size\">" . esc_html($d['credit']) . "</p>\n<!-- /wp:paragraph -->\n";
            }
            $slug = sanitize_title(preg_replace('/^\d{4}-\d{2}-\d{2}-/', '', $d['slug'])) . ($lang === 'es' ? '' : '-' . $lang);
            $post = [
                'post_type'    => 'post',
                'post_status'  => $status,
                'post_title'   => wp_strip_all_tags($d['title'][$lang]),
                'post_name'    => $slug,
                'post_excerpt' => isset($d['lead'][$lang]) ? wp_strip_all_tags($d['lead'][$lang]) : '',
                'post_content' => $content,
                'post_date'    => $d['date'] . ' 09:00:00',
                'post_category' => array_filter([esib_category($lang)]),
                'comment_status' => 'closed',
            ];
            if ($id) { $post['ID'] = $id; $r = wp_update_post(wp_slash($post), true); }
            else     { $r = wp_insert_post(wp_slash($post), true); }
            if (is_wp_error($r) || !$r) continue;
            $id = (int) $r;
            update_post_meta($id, '_esib_key', $key);
            update_post_meta($id, '_esib_hash', $hash);
            if (!empty($d['img_id'])) set_post_thumbnail($id, (int) $d['img_id']);
            if (function_exists('pll_set_post_language')) pll_set_post_language($id, $lang);
            $ids[$lang] = $id;
        }
        if (count($ids) > 1 && function_exists('pll_save_post_translations')) pll_save_post_translations($ids);
    }
    delete_transient('esib_lock');
    update_option('esib_last_sync', current_time('mysql'));
}

/* ---------- Archivo: todos los artículos visibles ---------- */

add_action('pre_get_posts', function ($q) {
    if (is_admin() || !$q->is_main_query()) return;
    if ($q->is_category(['blog', 'blog-ca', 'blog-en'])) $q->set('posts_per_page', 24);
});

/* ---------- Bloque en la portada ---------- */

function esib_txt($k, $lang) {
    $t = [
        'title' => ['es' => 'Del blog', 'ca' => 'Del blog', 'en' => 'From the blog'],
        'all'   => ['es' => 'Ver todo el blog →', 'ca' => 'Veure tot el blog →', 'en' => 'See the whole blog →'],
    ];
    return $t[$k][$lang] ?? $t[$k]['es'];
}

function esib_home_block() {
    $lang = function_exists('pll_current_language') ? (pll_current_language() ?: 'es') : 'es';
    $cat = get_term_by('slug', $lang === 'es' ? 'blog' : 'blog-' . $lang, 'category');
    if (!$cat) return '';
    $posts = get_posts(['post_type' => 'post', 'post_status' => 'publish', 'numberposts' => 3, 'cat' => $cat->term_id, 'lang' => $lang]);
    if (!$posts) return '';
    $h = '<section class="esib-home" id="blog"><h2>' . esc_html(esib_txt('title', $lang)) . '</h2><div class="esib-grid">';
    foreach ($posts as $p) {
        $h .= '<a class="esib-card" href="' . esc_url(get_permalink($p)) . '">';
        if (has_post_thumbnail($p)) $h .= get_the_post_thumbnail($p, 'medium_large', ['loading' => 'lazy']);
        $h .= '<span class="esib-date">' . esc_html(get_the_date('', $p)) . '</span>';
        $h .= '<strong>' . esc_html(get_the_title($p)) . '</strong>';
        $h .= '<span class="esib-lead">' . esc_html(wp_trim_words(get_the_excerpt($p), 26)) . '</span></a>';
    }
    $h .= '</div><p class="esib-all"><a href="' . esc_url(get_category_link($cat)) . '">' . esc_html(esib_txt('all', $lang)) . '</a></p></section>';
    return $h;
}

add_filter('the_content', function ($c) {
    if (is_admin() || !is_front_page() || !in_the_loop() || !is_main_query()) return $c;
    return $c . esib_home_block();
}, 20);

add_shortcode('eivissa_blog', 'esib_home_block');

add_action('wp_head', function () {
    echo '<style>.esib-home{margin:3rem auto;max-width:1200px;padding:0 1rem}.esib-home h2{margin-bottom:1rem}.esib-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:1.25rem}.esib-card{display:flex;flex-direction:column;gap:.4rem;text-decoration:none;color:inherit;background:#fff;border-radius:12px;overflow:hidden;box-shadow:0 2px 10px rgba(0,0,0,.08)}.esib-card img{width:100%;height:190px;object-fit:cover}.esib-card>span,.esib-card>strong{padding:0 1rem}.esib-card strong{font-size:1.1rem;line-height:1.3}.esib-date{font-size:.85rem;opacity:.7;margin-top:.4rem}.esib-lead{padding-bottom:1rem!important;font-size:.95rem}.esib-all{margin-top:1rem;font-weight:600}</style>';
});
