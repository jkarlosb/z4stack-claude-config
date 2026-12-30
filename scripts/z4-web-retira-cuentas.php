<?php
// z4-web-retira-cuentas.php — deja cuentas de WordPress sin rol, con contraseña aleatoria y sin sesiones (no las borra: conserva la autoría).
// Uso, desde la carpeta de la web:  Z4_CUENTAS="12:correo@dominio,20:otro@dominio" wp --skip-plugins --skip-themes eval-file - < este fichero
//   Sin Z4_APLICA=si solo mira. Se para si el ID no tiene ese correo o si Solid se quedaría sin destinatarios.
// SIEMPRE escribe rol, sesiones (IP, navegador, fechas) y dependencias ANTES de cerrar nada: guardar la salida en un fichero.
//   (Carlos, 30-dic-2026: cerré 16 cuentas sin guardar sus sesiones y se perdió la de jmb en NoroesteSalud, que era una pista.)
//   Con Ultimate Member activo se para, salvo Z4_UM=si (30-dic-2026: en z4studios.com los roles van solo con ese plugin y no lo dije antes).
// Deshacer: devolver el rol que dice la salida (wp user set-role <ID> <rol>) y poner contraseña nueva.
$L=array(); foreach(explode(",",(string)getenv("Z4_CUENTAS")) as $x) if(preg_match("#^(\d+):(\S+@\S+)$#",trim($x),$k)) $L[(int)$k[1]]=strtolower($k[2]);
if(!$L) exit("Falta Z4_CUENTAS=\"ID:correo,...\"\n");
$ap=getenv("Z4_APLICA")==="si"; global $wpdb; $h=preg_replace("#^www\.#","",parse_url(get_option("home"),PHP_URL_HOST));
echo "web=$h modo=".($ap?"APLICA":"en seco")."\n"; 
foreach($L as $id=>$c){$u=get_userdata($id); if(!$u||strtolower($u->user_email)!==$c) exit("ERROR: $id no es $c: paro\n");}
$st=get_option("itsec-storage"); $l=$st["notification-center"]["default_recipients"]["user_list"]??null; $t=get_user_by("email","tech@z4studios.com");
echo "solid=".json_encode($l)." tech=".($t?$t->ID.":".implode(",",$t->roles):"no")." admin_email_afectado=".(in_array(strtolower(get_option("admin_email")),$L)?"SI":"no")."\n";
foreach($L as $id=>$c){$u=get_userdata($id);$s=get_user_meta($id,"session_tokens",true);
 $p=$wpdb->get_var("SELECT COUNT(*) FROM $wpdb->posts WHERE post_author=$id");$a=get_user_meta($id,"_application_passwords",true);
 $w=$wpdb->get_var("SHOW TABLES LIKE '{$wpdb->prefix}woocommerce_api_keys'")?$wpdb->get_var("SELECT COUNT(*) FROM {$wpdb->prefix}woocommerce_api_keys WHERE user_id=$id"):"-";
 $k=$wpdb->get_var("SHOW TABLES LIKE '{$wpdb->prefix}wc_webhooks'")?$wpdb->get_var("SELECT COUNT(*) FROM {$wpdb->prefix}wc_webhooks WHERE user_id=$id"):"-";
 $o=$wpdb->get_col($wpdb->prepare("SELECT option_name FROM $wpdb->options WHERE option_value LIKE %s AND option_name NOT LIKE '%%transient%%' LIMIT 8","%".$wpdb->esc_like($c)."%"));
 echo "$id $u->user_login $c rol=".implode(",",$u->roles)." entradas=$p claves_app=".count((array)($a?:array()))." woo_api=$w webhooks=$k opciones=".implode(",",$o)."\n";
 foreach((array)$s as $x) if(is_array($x)) echo "  SESION ip=".($x["ip"]??"")." inicio=".gmdate("Y-m-d H:i",(int)($x["login"]??0))." fin=".gmdate("Y-m-d H:i",(int)($x["expiration"]??0))." ua=".substr($x["ua"]??"",0,110)."\n";}
$um=strpos((string)$wpdb->get_var("SELECT option_value FROM $wpdb->options WHERE option_name='active_plugins'"),"\"ultimate-member/")!==false; // directo a la tabla: --skip-plugins vacia get_option
if($um) echo "OJO: web con Ultimate Member: mirar en su ficha si los roles van solo con ese plugin y decirselo a Carlos antes\n";
if(!$ap) exit;
if($um&&getenv("Z4_UM")!=="si") exit("PARO: Ultimate Member activo. Con OK de Carlos, repetir con Z4_UM=si\n");
if(is_array($l)){$n=array_values(array_filter($l,function($x)use($L){return !(is_numeric($x)&&isset($L[(int)$x]));}));
 if($n!==array_values($l)){ if(!$n) exit("Solid se quedaria sin destinatarios: paro\n"); $m=count($st);$st["notification-center"]["default_recipients"]["user_list"]=$n;update_option("itsec-storage",$st);wp_cache_delete("itsec-storage","options");wp_cache_delete("alloptions","options");$z=get_option("itsec-storage");echo "solid ahora=".json_encode($z["notification-center"]["default_recipients"]["user_list"])." modulos $m -> ".count($z)."\n";}}
foreach($L as $id=>$c){wp_set_password(wp_generate_password(40,true,true),$id);WP_Session_Tokens::get_instance($id)->destroy_all();$u=new WP_User($id);$u->set_role("");clean_user_cache($id);$u=new WP_User($id);echo "retirado $id rol='".implode(",",$u->roles)."' sesiones=".count(WP_Session_Tokens::get_instance($id)->get_all())." edita=".(user_can($id,"edit_posts")?"SI":"no")." admin=".(user_can($id,"manage_options")?"SI":"no")."\n";}
