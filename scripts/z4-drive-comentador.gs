/**
 * z4-drive-comentador.gs — Da a agent-claudina@ permiso de Comentador en todos los ARCHIVOS
 * de una carpeta de Drive y de sus subcarpetas, para que Claude vea las sugerencias.
 * A las carpetas no les cambia nada: solo las recorre.
 *
 * Por qué (20-dic-2026): agent-claudina@ es Cloud Identity Free. En las unidades compartidas,
 * Google la deja en lector aunque se la haga comentadora de la unidad o de una carpeta
 * («Shared drives: Viewer only», https://docs.cloud.google.com/identity/docs/editions), pero
 * «puede comentar y editar los archivos que se le comparten directamente». Comprobado ese día
 * en 📘 Tecnología: el doc agent-hz498, compartido archivo a archivo, sale con sugerencias
 * (SUGGESTIONS_INLINE); «Wordpress Cache», que solo hereda de la carpeta, sin ellas.
 *
 * Dónde se ejecuta: en https://script.google.com, con la cuenta de Carlos (carlos.b@).
 * Usa el servicio avanzado de Drive (Drive API v3), que es el que la documentación de
 * Apps Script indica para unidades compartidas. En el editor: «Servicios» (+) → Drive API, v3.
 * Solo añade permisos, sin enviar correo: no borra ni cambia el contenido de nada.
 *
 * Uso:
 *   1. Con PRUEBA = true, ejecutar darComentador: solo escribe en el registro lo que haría.
 *      Las líneas «(hoy: sin acceso)» son archivos que Claude todavía no ve.
 *   2. Con PRUEBA = false, ejecutarlo hasta que el registro diga «Terminado». Para antes de
 *      los 6 minutos de Apps Script; al repetir, salta lo que ya tiene el permiso.
 *   3. Opcional: instalarDiario, para cubrir cada noche los archivos nuevos.
 * Deshacer: quitarComentador (con PRUEBA primero). Quita el permiso directo de comentador de
 * agent-claudina@ en esa carpeta, también los que se dieron a mano antes del script.
 */
const CARPETA_ID = '1-jl0Dv3zuOqK-0BCL4_gKhDitTZehElf'; // 📘 Tecnología
const EMAIL = 'agent-claudina@z4studios.com';
const PRUEBA = true;               // true: solo lista. false: aplica los cambios.
const LIMITE_MS = 5 * 60 * 1000;   // margen antes del tope de 6 minutos de Apps Script

const CARPETA = 'application/vnd.google-apps.folder';
const ACCESO_DIRECTO = 'application/vnd.google-apps.shortcut';
const VE_SUGERENCIAS = ['commenter', 'writer', 'fileOrganizer', 'organizer', 'owner'];
const TODAS = { supportsAllDrives: true };

function darComentador() {
  recorrer_((f, ruta, n) => {
    const mio = permisosDe_(f.id);
    if (mio.some(p => VE_SUGERENCIAS.indexOf(p.role) !== -1)) { n.yaTenia++; return; }
    console.log((PRUEBA ? '[prueba] ' : '') + 'Comentador: ' + ruta + ' / ' + f.name +
      (mio.length ? '' : ' (hoy: sin acceso)'));
    if (!PRUEBA) {
      Drive.Permissions.create({ role: 'commenter', type: 'user', emailAddress: EMAIL }, f.id,
        { supportsAllDrives: true, sendNotificationEmail: false });
    }
    n.cambiados++;
  });
}

function quitarComentador() {
  recorrer_((f, ruta, n) => {
    const directos = permisosDe_(f.id).filter(p => p.role === 'commenter' && !heredado_(p));
    if (!directos.length) { n.yaTenia++; return; }
    console.log((PRUEBA ? '[prueba] ' : '') + 'Quito comentador: ' + ruta + ' / ' + f.name);
    if (!PRUEBA) directos.forEach(p => Drive.Permissions.remove(f.id, p.id, TODAS));
    n.cambiados++;
  });
}

function instalarDiario() {
  if (PRUEBA) throw new Error('Pon PRUEBA = false antes de instalar la ejecución diaria.');
  ScriptApp.newTrigger('darComentador').timeBased().everyDays(1).atHour(4).create();
  console.log('Instalado: darComentador cada día hacia las 4:00. Para quitarlo: Activadores (reloj).');
}

// Permisos de agent-claudina@ en un archivo (en unidades compartidas, también los heredados).
function permisosDe_(id) {
  const r = Drive.Permissions.list(id, Object.assign(
    { fields: 'permissions(id,role,type,emailAddress,permissionDetails)' }, TODAS));
  return (r.permissions || []).filter(p => (p.emailAddress || '').toLowerCase() === EMAIL);
}

function heredado_(p) {
  return (p.permissionDetails || []).length > 0 && p.permissionDetails.every(d => d.inherited);
}

function hijos_(carpetaId) {
  const lista = [];
  let token;
  do {
    const r = Drive.Files.list({
      q: "'" + carpetaId + "' in parents and trashed = false",
      fields: 'nextPageToken, files(id, name, mimeType)', pageSize: 1000, pageToken: token,
      supportsAllDrives: true, includeItemsFromAllDrives: true,
    });
    (r.files || []).forEach(f => lista.push(f));
    token = r.nextPageToken;
  } while (token);
  return lista;
}

function recorrer_(accion) {
  const inicio = Date.now();
  const n = { revisados: 0, cambiados: 0, yaTenia: 0, accesosDirectos: 0, errores: 0 };
  const raiz = Drive.Files.get(CARPETA_ID, Object.assign({ fields: 'name' }, TODAS));
  const pila = [{ id: CARPETA_ID, ruta: raiz.name }];
  while (pila.length) {
    const c = pila.pop();
    for (const f of hijos_(c.id)) {
      if (f.mimeType === CARPETA) { pila.push({ id: f.id, ruta: c.ruta + ' / ' + f.name }); continue; }
      if (Date.now() - inicio > LIMITE_MS) {
        console.log('PARADO POR TIEMPO: vuelve a ejecutarlo; salta lo que ya está hecho.');
        console.log(JSON.stringify(n));
        return n;
      }
      n.revisados++;
      // Un acceso directo apunta a un archivo que puede estar en otra carpeta: no se toca.
      if (f.mimeType === ACCESO_DIRECTO) { n.accesosDirectos++; continue; }
      try {
        accion(f, c.ruta, n);
      } catch (e) {
        n.errores++;
        console.log('ERROR en ' + c.ruta + ' / ' + f.name + ' (' + f.id + '): ' + e.message);
      }
    }
  }
  console.log('Terminado: revisada toda la carpeta.' + (PRUEBA ? ' (PRUEBA: no se ha cambiado nada)' : ''));
  console.log(JSON.stringify(n));
  return n;
}
