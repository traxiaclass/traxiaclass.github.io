// Guarda los contactos de la web en una hoja de Google.
// 1) Crea una hoja de cálculo en Google Sheets. 2) Extensiones > Apps Script, pega este código.
// 3) Implementar > Nueva implementación > Aplicación web > Acceso: "Cualquier usuario". 4) Copia la URL en assets/config.js (leadsEndpoint).
function doPost(e) {
  var ss = SpreadsheetApp.getActiveSpreadsheet();
  var sh = ss.getSheetByName('Contactos') || ss.insertSheet('Contactos');
  var cols = ['fecha','formulario','pagina','nombre','contacto','interes','empresa','plazo','detalle','tipo','documento'];
  if (sh.getLastRow() === 0) sh.appendRow(cols);
  var d = JSON.parse(e.postData.contents);
  sh.appendRow(cols.map(function (c) { return d[c] || ''; }));
  return ContentService.createTextOutput('ok');
}
