---
name: z4-webs-prioridad
description: Webs VIP, urgentes y no urgentes de Z4 - qué web es de cada nivel y dónde tiene que estar igual (CLAUDE.md global, Z4 Servers, listas del vigía de Site24x7, monitores de Site24x7, reglas de Zentralita y vigía de soporte@). Úsala siempre que se hable de una web VIP, de si una caída es urgencia o no, de la prioridad de una web, de un monitor de Site24x7 o del grupo al que avisa el vigía, y al dar de alta o de baja una web.
---

# Webs VIP, urgentes y no urgentes: revisar todos los sitios
(Carlos, 19-dic-2026: «Cada vez que toquemos el tema de webs VIP, urgentes y no urgentes, debes revisar Z4 Servers (sheet) y el vigía, etc., monitores». Nace de la queja del 19-dic, 02:12: la regla de caídas no urgentes del 18-dic solo la tenía Zentralita y el vigía siguió avisando en URGENCIAS.)

Protocolo de Drive: aún no hay. Si el tema vuelve, proponer a Carlos crear uno (regla B del global).

## Los tres niveles
- **VIP** (urgencia muy grave): aviso en URGENCIAS, mención a los tres, umbral `UMBRAL_VIP` (5 min), salvo las de `inmediato.txt` (PR), con `UMBRAL_INMEDIATO` (2 min) (Carlos, 20-dic-2026).
- **Urgente** (lo normal): URGENCIAS, mención a los tres, umbral `UMBRAL` (10 min).
- **No urgente**: General del grupo del equipo, umbral `UMBRAL` (10 min), sin menciones y **sin tarea automática**: si el equipo la pide, la abre Zentralita (Carlos, 19-dic-2026; el tema «Caídas (no urgentes) [id: 849]» se usó unas horas y se cerró).
- **De momento, solo las VIP en URGENCIAS (Carlos, 20-dic-2026):** `SOLO_VIP=1` en `vigia.conf` hace que las urgentes avisen como no urgentes (General, sin menciones ni tarea) y `UMBRAL` pasa a 15 min «para que no avisen si se caen y vuelven solas». Las listas no cambian: quitando la línea `SOLO_VIP=1` (y `UMBRAL=10`) vuelven los tres niveles.

## Los sitios, que tienen que decir lo mismo (revisarlos todos, siempre)
1. **CLAUDE.md global, sección O**: clientes y webs VIP (la regla).
2. **[Z4 Servers](https://docs.google.com/spreadsheets/d/1HcJSjMk8ttA0_Su0g0HFMiUR6ueIJkV5aAyrGouEA7g/edit?gid=0#gid=0), pestaña «Webs»**: columna C «Prioridad» (número; 1000 = Z4 STUDIOS), B «Hosting» (✓ = la mantenemos) y N «Servidor». No tiene columna de nivel de aviso: el nivel vive en las listas del vigía.
3. **Vigía de Site24x7** (`~/.config/z4-site24x7/`, en agent-hz498, código en `claude-config/agent-hz498/scripts/z4-site24x7-vigia`):
   - `vip.txt` y `no-urgente.txt`: nombres exactos de monitor (`^Nombre$`); lo que no está en ninguna, urgente. VIP manda sobre no urgente.
   - `inmediato.txt`: webs que avisan con `UMBRAL_INMEDIATO`; solo cambia el umbral, el nivel sale de las otras listas.
   - `servidores.txt`: servidor, proveedor, dominio y alias SSH de cada monitor, para la primera lectura del aviso (Carlos, 20-dic-2026). Cada monitor, su línea; en SiteGround el alias va como «-» hasta confirmar su llave (una conexión fallida puede bloquear la IP de agent-hz498).
   - `vigia.conf`: `UMBRAL`, `UMBRAL_VIP`, `UMBRAL_INMEDIATO`, `GRUPO_AVISO` (URGENCIAS) y `TEMA_NO_URGENTE` (vacío = General, lo que quiere Carlos).
   - Antes de cambiar una lista, copia con fecha (`<fichero>.antes-AAAAMMDD-HHMM`); después, comprobar la lista contra los nombres reales (punto 4) y que ninguna no urgente case con VIP.
4. **Monitores de Site24x7**: cada web con Hosting ✓ en Z4 Servers tiene que tener su monitor, con el nombre que usan las listas. La lista de nombres sale de la API con el token del vigía (`current_status`), **con OK de Carlos** (regla de tokens, sección H). El token es de solo lectura: **los monitores los crea Nuria** (o Carlos); a ella se le dice el nombre exacto que debe poner.
5. **Zentralita**: `claude-config/agent-hz498/telegram/centralita/CLAUDE.md`, «Caídas que no son urgencia» (General y tarea solo si se pide). **Desde el 20-dic-2026 no lleva lista de webs** (commit bda281b): remite a `no-urgente.txt`, así que un cambio de nivel no se le pasa ni necesita instalación (Carlos: «¿por qué no vale con decírtelo y tú cambias un fichero con la lista y ya está?»). Solo se toca si cambia cómo se avisa (grupo, tema, tarea).
6. **Vigía de soporte@**: `~/.config/z4-soporte/clientes.txt` (prioridad por cliente: Pedro y Lucas, máxima).

Al terminar: decir a Carlos qué sitio no cuadraba con qué, qué se ha cambiado y cómo se deshace, y apuntar lo que quede en su `~/work/.claude/pendientes-<nombre>.md` (o en uno nuevo con su punto en `prioridades.md`).

## Foto del 19-dic-2026 (02:3x)
- VIP en el vigía: Prnoticias, Website - prnoticias.com, SSL - prnoticias.com, Agencia IAP, Corner Salud, Z4 STUDIOS y Dolibarr (añadido el 19-dic).
- No urgentes: Android Foros, iPad Foros, PS4 Foros, Smart TV Foros, www.foroipod.com, XOF (Xbox One Foros), Windows Foros y Tizen Foros (sin monitor aún), iOSXtreme, Smart TV Noticias, Gestion@, Díaz Aparicio - Despacho de abogados, Profesionales Farmaceuticos y El Correo del Orinoco. Añadidos el 20-dic-2026 (Carlos): BLOG El Cerebro de Aparicio y El Cerebro de Aparicio (la web principal).
- Webs con Hosting ✓ en Z4 Servers sin monitor: Windows Foros, Tizen Foros y clubagencias.com (Carlos: «sin duda sí»; encargados a Nuria para el lunes 21-dic); Z4 Cubicaje, xthefirst.com, xpramerican.com, xthelastuniverse.com, ankalog.es (de baja el 4-ene-2027) y Beagle (prioridad 0): lo que diga Nuria (Carlos, 19-dic-2026).

## Pendiente (el detalle, en `~/work/.claude/pendientes.md`, el buzón; al cerrarlo, quita la línea)
- Monitores que faltan y su nivel (bloque «Desde Telegram», 18-dic, 12:40 → «En marcha (19-dic…)»).
- Idea, sin decidir: un script que compare Z4 Servers, los monitores y las dos listas, en lugar de hacerlo a mano.
