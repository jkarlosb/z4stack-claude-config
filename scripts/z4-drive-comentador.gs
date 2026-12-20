/**
 * z4-drive-comentador.gs — Da a agent-claudina@ permiso de Comentador en todos los archivos
 * de una carpeta de Drive y de sus subcarpetas, para que Claude vea las sugerencias.
 *
 * Por qué (20-dic-2026): agent-claudina@ es Cloud Identity Free. En las unidades compartidas,
 * Google la deja en lector aunque se la haga comentadora de la unidad o de una carpeta
 * («Shared drives: Viewer only», https://docs.cloud.google.com/identity/docs/editions).
 * Solo puede comentar en los archivos que se le comparten uno a uno, y un lector no ve
 * las sugerencias. Este script los comparte uno a uno.
 *
 * Dónde se ejecuta: en https://script.google.com, con la cuenta de Carlos (carlos.b@).
 * No se ejecuta en ningún servidor ni en el Mac. Solo añade permisos: no borra ni cambia
 * el contenido de los archivos.
 *
 * Uso:
 *   1. Con PRUEBA = true, ejecutar darComentador: solo escribe en el registro lo que haría.
 *      Revisar las líneas «antes: NONE»: son archivos que Claude todavía no ve.
 *   2. Con PRUEBA = false, ejecutarlo hasta que el registro diga «Terminado». Para antes de
 *      los 6 minutos que permite Apps Script. Al volver a ejecutarlo, salta los archivos
 *      que ya tienen el permiso.
 *   3. Opcional: instalarDiario, para que cada noche cubra también los archivos nuevos.
 * Deshacer: quitarComentador (también con PRUEBA primero). Quita el permiso directo de
 * comentador de agent-claudina@ en esa carpeta, incluidos los que se dieron a mano antes.
 */
const CARPETA_ID = '1-jl0Dv3zuOqK-0BCL4_gKhDitTZehElf'; // 📘 Tecnología
const EMAIL = 'agent-claudina@z4studios.com';
const PRUEBA = true;               // true: solo lista. false: aplica los cambios.
const LIMITE_MS = 5 * 60 * 1000;   // margen antes del tope de 6 minutos de Apps Script

const YA_VE_SUGERENCIAS = [
  DriveApp.Permission.COMMENT, DriveApp.Permission.EDIT, DriveApp.Permission.OWNER,
  DriveApp.Permission.ORGANIZER, DriveApp.Permission.FILE_ORGANIZER,
];

function darComentador() {
  recorrer_((f, carpeta, n) => {
    const acceso = f.getAccess(EMAIL);
    if (YA_VE_SUGERENCIAS.indexOf(acceso) !== -1) { n.yaTenia++; return; }
    console.log((PRUEBA ? '[prueba] ' : '') + 'Comentador: ' + carpeta.getName() + ' / ' +
      f.getName() + ' (antes: ' + acceso + ')');
    if (!PRUEBA) f.addCommenter(EMAIL);
    n.cambiados++;
  });
}

function quitarComentador() {
  recorrer_((f, carpeta, n) => {
    const esta = f.getCommenters().some(u => u.getEmail() === EMAIL);
    if (!esta) { n.yaTenia++; return; }
    console.log((PRUEBA ? '[prueba] ' : '') + 'Quito comentador: ' + carpeta.getName() + ' / ' + f.getName());
    if (!PRUEBA) f.removeCommenter(EMAIL);
    n.cambiados++;
  });
}

function instalarDiario() {
  if (PRUEBA) throw new Error('Pon PRUEBA = false antes de instalar la ejecución diaria.');
  ScriptApp.newTrigger('darComentador').timeBased().everyDays(1).atHour(4).create();
  console.log('Instalado: darComentador cada día hacia las 4:00. Para quitarlo: Activadores (icono del reloj).');
}

function recorrer_(accion) {
  const inicio = Date.now();
  const n = { revisados: 0, cambiados: 0, yaTenia: 0, accesosDirectos: 0, errores: 0 };
  const pila = [DriveApp.getFolderById(CARPETA_ID)];
  while (pila.length) {
    const carpeta = pila.pop();
    const subcarpetas = carpeta.getFolders();
    while (subcarpetas.hasNext()) pila.push(subcarpetas.next());
    const archivos = carpeta.getFiles();
    while (archivos.hasNext()) {
      if (Date.now() - inicio > LIMITE_MS) {
        console.log('PARADO POR TIEMPO: vuelve a ejecutarlo; salta lo que ya está hecho.');
        console.log(JSON.stringify(n));
        return n;
      }
      const f = archivos.next();
      n.revisados++;
      // Un acceso directo apunta a un archivo que puede estar en otra carpeta: no se toca.
      if (f.getMimeType() === MimeType.SHORTCUT) { n.accesosDirectos++; continue; }
      try {
        accion(f, carpeta, n);
      } catch (e) {
        n.errores++;
        console.log('ERROR en ' + f.getName() + ' (' + f.getId() + '): ' + e.message);
      }
    }
  }
  console.log('Terminado: revisada toda la carpeta.' + (PRUEBA ? ' (PRUEBA: no se ha cambiado nada)' : ''));
  console.log(JSON.stringify(n));
  return n;
}
