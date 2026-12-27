<?php
/**
 * Plugin Name: Z4 - Freno de carga
 * Description: Si ya hay demasiadas páginas cargándose a la vez para visitantes sin sesión, responde 503 al momento en vez de abrir otro proceso PHP. Así un aluvión de bots satura solo esta web y no el servidor entero. Se quita borrando este fichero.
 * Author: Z4 Studios
 * Version: 1.0
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

( function () {
	$huecos = 6; // procesos PHP a la vez para visitantes sin sesión (un día normal: como mucho 2, 23-dic-2026)
	$dir    = dirname( ABSPATH ) . '/z4-freno'; // fuera de public_html

	if ( PHP_SAPI === 'cli' || ( defined( 'DOING_CRON' ) && DOING_CRON ) || is_admin() ) {
		return;
	}
	foreach ( array_keys( $_COOKIE ) as $c ) {
		if ( 0 === strpos( $c, 'wordpress_logged_in_' ) ) {
			return; // gente con sesión: administradores y clientes
		}
	}
	$uri = isset( $_SERVER['REQUEST_URI'] ) ? rawurldecode( $_SERVER['REQUEST_URI'] ) : '/';
	// Nunca se frena: pago, carrito, cuenta, avisos de Stripe, API de la tienda, cron y panel.
	if ( preg_match( '#/(wp-json|wp-admin|wp-cron\.php|wp-login\.php|carrito|cart|finalizar-compra|checkout|mi-cuenta|my-account)(/|\?|$)|wc-ajax=|wc-api=#i', $uri ) ) {
		return;
	}

	$prueba = isset( $_SERVER['HTTP_X_Z4_PRUEBA_FRENO'] ) && isset( $_SERVER['REMOTE_ADDR'] ) && '54.38.78.60' === $_SERVER['REMOTE_ADDR'];
	if ( ! $prueba ) {
		if ( ! is_dir( $dir ) && ! @mkdir( $dir, 0700 ) ) {
			return; // sin carpeta, no frena nada
		}
		for ( $i = 1; $i <= $huecos; $i++ ) {
			$f = @fopen( "$dir/hueco-$i", 'c' );
			if ( $f && flock( $f, LOCK_EX | LOCK_NB ) ) {
				$GLOBALS['z4_freno_hueco'] = $f; // se suelta solo al terminar el proceso
				return;
			}
			if ( $f ) {
				fclose( $f );
			}
		}
	}

	// Sin hueco libre (o prueba desde agent-hz498): 503 al momento y una línea en el registro.
	@file_put_contents( "$dir/rechazos.log", gmdate( 'c' ) . ' ' . ( $_SERVER['REMOTE_ADDR'] ?? '-' ) . ' ' . substr( $uri, 0, 120 ) . ( $prueba ? ' PRUEBA' : '' ) . "\n", FILE_APPEND | LOCK_EX );
	http_response_code( 503 );
	header( 'Retry-After: 30' );
	header( 'Cache-Control: no-store' );
	header( 'X-Z4-Bloqueo: freno-carga' );
	header( 'Content-Type: text/html; charset=utf-8' );
	echo '<!doctype html><meta charset="utf-8"><title>Un momento</title><p>Hay muchas visitas ahora mismo. Vuelve a cargar la página en unos segundos.</p>';
	exit;
} )();
