<?php
// z4-web-admins.php (30-dic-2026): lista, en solo lectura, los administradores de un WordPress y toda cuenta @z4studios.com o
// @z4studios.es, con su rol, entradas publicadas, último acceso guardado y claves de aplicación. Los correos de clientes salen
// tapados. Sirve al dar de baja a alguien y al revisar una web: ¿quién puede entrar todavía?
// Uso, dentro de la carpeta de la web: wp --skip-plugins --skip-themes eval-file - < z4-web-admins.php
// Límite: «último acceso» sale de las sesiones guardadas; si se cerraron, sale «-» aunque la persona entrara.
global $wpdb; $z='#@z4studios\.(com|es)$#i';
$st=get_option("itsec-storage"); $l=$st["notification-center"]["default_recipients"]["user_list"]??null;
echo get_option("siteurl")." · avisos de Solid a: ".($l===null?"sin Solid":json_encode($l))."\n";
foreach(get_users() as $u){ $a=in_array("administrator",$u->roles,true); if(!$a&&!preg_match($z,$u->user_email)) continue;
 $s=get_user_meta($u->ID,"session_tokens",true); $t=0; if(is_array($s)) foreach($s as $x) $t=max($t,$x["login"]??0);
 $k=get_user_meta($u->ID,"_application_passwords",true);
 echo ($a?"ADMIN ":"      ").$u->ID." ".$u->user_login." ".(preg_match($z,$u->user_email)?$u->user_email:preg_replace("#^[^@]*#","*",$u->user_email))
  ." rol=".(implode(",",$u->roles)?:"ninguno")." publicados=".(int)$wpdb->get_var($wpdb->prepare("SELECT COUNT(*) FROM $wpdb->posts WHERE post_author=%d AND post_status='publish'",$u->ID))
  ." ultimo=".($t?gmdate("Y-m-d",$t):"-")." claves_app=".(is_array($k)?count($k):0)."\n"; }
