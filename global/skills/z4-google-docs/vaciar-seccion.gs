// Vacía una sección de un Google Doc y deja solo sus títulos y la nota de arriba.
// Cambiar INICIO, FIN y NOTA en cada uso (los de ahora son los de clubagencias, 15-dic-2026).
// 1) Ejecutar "contar": no cambia nada. 2) Si cuadra, ejecutar "vaciar".
const INICIO = 'Proyecto clubagencias.com (antes X PR American)'; // título 1 de la sección
const FIN = 'Proyecto Web xthelastuniverse.com';                  // título 1 de la sección siguiente
const NOTA = 'No escribir debajo';                                // se conserva todo hasta esta línea

function contar() { recorrer_(false); }
function vaciar() { recorrer_(true); }

function recorrer_(borrar) {
  const T = DocumentApp.ElementType, H = DocumentApp.ParagraphHeading;
  const esParrafo = e => e.getType() === T.PARAGRAPH || e.getType() === T.LIST_ITEM;
  const texto = e => esParrafo(e) ? e.getText().trim() : '';
  const esH1 = e => esParrafo(e) && e.getHeading() === H.HEADING1;
  const body = DocumentApp.getActiveDocument().getTabs()[0].asDocumentTab().getBody();
  const hijos = [];
  for (let i = 0; i < body.getNumChildren(); i++) hijos.push(body.getChild(i));

  const inicios = hijos.map((e, i) => esH1(e) && texto(e) === INICIO ? i : -1).filter(i => i >= 0);
  const fines = hijos.map((e, i) => esH1(e) && texto(e) === FIN ? i : -1).filter(i => i >= 0);
  if (inicios.length !== 1 || fines.length !== 1 || fines[0] <= inicios[0])
    throw new Error('Límites no claros, no se toca nada: inicio ' + inicios + ' / fin ' + fines);
  const ini = inicios[0], fin = fines[0];
  const nota = hijos.findIndex((e, i) => i > ini && i < fin && texto(e).includes(NOTA));
  if (nota < 0) throw new Error('No encuentro la nota, no se toca nada');

  const quitar = [];
  let titulos = 0, otrosH1 = 0, imagenes = 0, tablas = 0;
  for (let i = nota + 1; i < fin; i++) {
    const e = hijos[i];
    if (e.getType() === T.TABLE) tablas++;
    if (e.findElement) {
      let r = null;
      while ((r = e.findElement(T.INLINE_IMAGE, r))) imagenes++;
    }
    if (e.getType() === T.PARAGRAPH) imagenes += e.getPositionedImages().length;
    if (esH1(e) && texto(e)) otrosH1++;
    if (esParrafo(e) && e.getHeading() !== H.NORMAL && texto(e)) titulos++;
    else quitar.push(e);
  }
  console.log('Se quedan ' + titulos + ' títulos. Se quitan ' + quitar.length + ' elementos. Imágenes en la sección: ' +
    imagenes + '. Tablas: ' + tablas + '. Otros títulos 1 dentro: ' + otrosH1);
  if (!borrar) return console.log('Solo recuento: no se ha cambiado nada.');
  for (let i = quitar.length - 1; i >= 0; i--) body.removeChild(quitar[i]);
  console.log('Hecho.');
}
