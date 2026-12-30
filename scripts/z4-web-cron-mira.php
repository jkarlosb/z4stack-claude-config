<?php
/**
 * z4-web-cron-mira.php: ¿se ejecutan las tareas programadas de una web WordPress? Solo lectura.
 *
 * Uso (en la carpeta de la web):  wp --skip-plugins --skip-themes eval-file - < z4-web-cron-mira.php
 *
 * Por qué (30-dic-2026, NoroesteSalud y Decoflor, paradas desde marzo y abril de 2025): W3 Total Cache dejó su
 * wp-content/object-cache.php con la caché de objetos apagada. WordPress guarda ahí el bloqueo del cron, no lo
 * encuentra en la petición siguiente y sale sin hacer nada: ni tareas, ni parches de seguridad. Arreglo: mover ese
 * fichero fuera de la web (el propio plugin lo borra cuando la caché está apagada).
 *
 * NUNCA pedir /wp-cron.php con curl «para ver»: ejecuta las tareas atrasadas. Ni leer wp-config.php: las constantes
 * salen de defined(). (Los dos errores se cometieron ese día.)
 * Antes de revivir tareas paradas: copia de la BD, `wp cron event list` y quitar lo que no deba correr (updraft_backup
 * con UpdraftPlus en manual llena el disco). Después: z4-web-revisa.py. Astra regenera su CSS y JS con otro nombre, y
 * las páginas en caché de SiteGround piden el viejo: 404 hasta copiarlo con ese nombre o vaciar la caché.
 */
$f = WP_CONTENT_DIR . '/w3tc-config/master.php';
$w3 = 'sin W3TC';
if ( is_file( $f ) ) {
	$j  = json_decode( preg_replace( '/^<\?php exit; \?>/', '', file_get_contents( $f ) ), true );
	$w3 = ! empty( $j['objectcache.enabled'] ) ? 'encendida' : 'apagada';
}
$d = WP_CONTENT_DIR . '/object-cache.php';
$fichero = is_file( $d ) ? ( strpos( file_get_contents( $d ), 'W3TC' ) !== false ? 'de W3TC' : 'de otro' ) : 'no hay';
$n = 0;
$m = PHP_INT_MAX;
foreach ( (array) _get_cron_array() as $t => $x ) {
	if ( is_int( $t ) && $t < time() - 86400 ) {
		$n += count( (array) $x );
		$m  = min( $m, $t );
	}
}
$v = (int) wp_next_scheduled( 'wp_version_check' );
$malo = 'de W3TC' === $fichero && 'apagada' === $w3;
echo parse_url( home_url(), PHP_URL_HOST ) . ' | WP ' . $GLOBALS['wp_version'] . ' | PHP (consola) ' . PHP_VERSION
	. " | atrasadas más de 1 día: $n" . ( $n ? ' (desde ' . gmdate( 'Y-m-d', $m ) . ')' : '' )
	. ' | busca versiones: ' . ( $v ? gmdate( 'Y-m-d', $v ) : 'nunca' )
	. ' | cron de WP: ' . ( defined( 'DISABLE_WP_CRON' ) && DISABLE_WP_CRON ? 'apagado a propósito' : 'normal' )
	. " | object-cache.php: $fichero, caché de objetos de W3TC: $w3"
	. ( $malo ? ' | ⚠ ese fichero sobra y puede parar el cron' : '' )
	. ( $v && $v < time() - 86400 ? ' | ⚠ PARADO: no se parchea sola' : '' ) . "\n";
