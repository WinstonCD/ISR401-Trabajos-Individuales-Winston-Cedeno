/**
 * Crea dos Google Forms (Kano y votación ponderada) para TA-IND-02.
 * Uso: script.google.com > Nuevo proyecto > pegar > ejecutar crearFormularios().
 * Los enlaces quedan en Ver > Registros de ejecución.
 * Los formularios no piden nombre ni correo.
 */
var CARACTERISTICAS = [
  ['C1', 'Aviso automático por WhatsApp o SMS cuando cambia el estado de su vehículo'],
  ['C2', 'Consulta del historial de servicios de un vehículo por su placa'],
  ['C3', 'Alerta cuando un repuesto baja del stock mínimo'],
  ['C4', 'Cotización por escrito que el cliente aprueba o rechaza antes de reparar'],
  ['C5', 'Comprobante de entrega con el detalle de trabajos y repuestos'],
  ['C6', 'Registro de abonos parciales con saldo pendiente visible'],
  ['C7', 'Uso del sistema desde el celular'],
  ['C8', 'Seguimiento del estado de la reparación (recibido, diagnóstico, en reparación, terminado)']
];

var REQUISITOS = [
  ['RF-01', 'Registrar la recepción del vehículo (placa, marca, modelo, kilometraje, motivo)'],
  ['RF-02', 'Generar una orden de trabajo con número único'],
  ['RF-03', 'Cambiar el estado de la orden (recibido, diagnóstico, en reparación, esperando repuesto, terminado, entregado)'],
  ['RF-04', 'Asignar mecánicos a cada orden de trabajo'],
  ['RF-05', 'Elaborar cotización y registrar su aprobación o rechazo'],
  ['RF-06', 'Registrar repuestos usados y descontarlos del inventario'],
  ['RF-07', 'Mostrar stock y alertar cuando baje del mínimo'],
  ['RF-08', 'Registrar compras a proveedores y aumentar el stock'],
  ['RF-09', 'Notificar al cliente por WhatsApp o SMS cuando cambie el estado'],
  ['RF-10', 'Consultar el historial de servicios por placa'],
  ['RF-11', 'Emitir comprobante de entrega'],
  ['RF-12', 'Registrar pagos y abonos parciales con saldo pendiente'],
  ['RC-01', 'El historial de una placa se muestra en máximo 2 segundos'],
  ['RC-02', 'Registrar una recepción completa en menos de 3 minutos'],
  ['RC-03', 'Sistema disponible al menos 99 % en horario laboral'],
  ['RC-04', 'Respaldo automático diario y restauración en menos de 1 hora'],
  ['RC-05', 'Contraseña de mínimo 8 caracteres y bloqueo tras 5 intentos fallidos'],
  ['RC-06', 'Cotizaciones, precios y pagos solo para administrador y caja, con auditoría'],
  ['RC-07', 'Tareas principales en máximo 4 clics'],
  ['RC-08', 'Funciona en Chrome y Firefox y en pantallas de celular']
];

var OPCIONES = ['Me gusta', 'Es básico / lo espero', 'Me da igual', 'Lo tolero', 'No me gusta'];

function crearFormularios() {
  crearKano();
  crearVotacion();
}

function consentimiento(form) {
  form.addCheckboxItem()
    .setTitle('Consentimiento')
    .setHelpText('Participo voluntariamente en esta encuesta académica de la UTEQ. Mis respuestas se usarán solo para fines de la asignatura y no se publicarán datos personales.')
    .setChoiceValues(['Acepto participar'])
    .setRequired(true);
}

function crearKano() {
  var form = FormApp.create('Kano - Sistema para taller mecánico');
  form.setDescription('Encuesta académica (UTEQ, Ingeniería de Requerimientos). Para cada característica responda dos preguntas. Dura unos 5 minutos.');
  form.setCollectEmail(false);
  consentimiento(form);
  form.addMultipleChoiceItem()
    .setTitle('Su relación con los talleres mecánicos')
    .setChoiceValues(['Propietario o administrador', 'Mecánico o empleado', 'Cliente'])
    .setRequired(true);
  CARACTERISTICAS.forEach(function (c) {
    form.addPageBreakItem().setTitle(c[0] + ' · ' + c[1]);
    form.addMultipleChoiceItem()
      .setTitle(c[0] + '-F. Si el sistema TIENE esta característica, ¿cómo se siente?')
      .setHelpText(c[1])
      .setChoiceValues(OPCIONES).setRequired(true);
    form.addMultipleChoiceItem()
      .setTitle(c[0] + '-D. Si el sistema NO tiene esta característica, ¿cómo se siente?')
      .setHelpText(c[1])
      .setChoiceValues(OPCIONES).setRequired(true);
  });
  Logger.log('KANO (responder): ' + form.getPublishedUrl());
  Logger.log('KANO (editar): ' + form.getEditUrl());
}

function crearVotacion() {
  var form = FormApp.create('Votación de 100 puntos - Sistema para taller mecánico');
  form.setDescription('Encuesta académica (UTEQ). Reparta EXACTAMENTE 100 puntos entre los 20 requisitos: más puntos a lo más importante para usted. Puede dejar 0 en los que no le importen.');
  form.setCollectEmail(false);
  consentimiento(form);
  var val = FormApp.createTextValidation()
    .setHelpText('Ingrese un número entero entre 0 y 100')
    .requireNumberBetween(0, 100).build();
  REQUISITOS.forEach(function (r) {
    form.addTextItem().setTitle(r[0] + ' ' + r[1]).setValidation(val).setRequired(true);
  });
  Logger.log('VOTACION (responder): ' + form.getPublishedUrl());
  Logger.log('VOTACION (editar): ' + form.getEditUrl());
}
