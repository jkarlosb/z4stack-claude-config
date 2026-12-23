<?php
/**
 * Plugin Name: Z4 - Carrito solo desde la web
 * Description: Rechaza con 403 los POST a la API de tienda de WooCommerce (/wc/store/) que no vienen de una página de esta misma web. Se quita borrando este fichero.
 * Author: Z4 Studios
 * Version: 1.0
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

if ( isset( $_SERVER['REQUEST_METHOD'], $_SERVER['REQUEST_URI'], $_SERVER['HTTP_HOST'] )
	&& 'POST' === $_SERVER['REQUEST_METHOD']
	&& false !== strpos( rawurldecode( $_SERVER['REQUEST_URI'] ), '/wc/store/' )
) {
	$z4_web    = preg_replace( '/^www\./', '', strtolower( strtok( $_SERVER['HTTP_HOST'], ':' ) ) );
	$z4_origen = isset( $_SERVER['HTTP_REFERER'] ) ? parse_url( $_SERVER['HTTP_REFERER'], PHP_URL_HOST ) : '';
	$z4_origen = preg_replace( '/^www\./', '', strtolower( (string) $z4_origen ) );

	if ( $z4_origen !== $z4_web ) {
		http_response_code( 403 );
		header( 'Content-Type: application/json; charset=utf-8' );
		header( 'Cache-Control: no-store' );
		header( 'X-Z4-Bloqueo: carrito-solo-web' );
		echo '{"code":"z4_carrito_solo_web","message":"No se ha podido usar el carrito. Vuelve a cargar la página e inténtalo de nuevo.","data":{"status":403}}';
		exit;
	}
	unset( $z4_web, $z4_origen );
}
