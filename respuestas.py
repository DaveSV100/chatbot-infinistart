"""Sistema de respuestas del asistente de InfiniStart.

El modelo detecta la intención del mensaje y aquí se elige la respuesta. Todas las respuestas son
plantillas revisadas por el equipo: el bot nunca inventa precios ni condiciones. Si el mensaje no es
de InfiniStart o el modelo no está seguro, el chat pasa a una persona.
"""

SITIO = "infinistart.com"

PLANES = (
    "Tenemos 3 planes mensuales:\n"
    "• Gratis ($0): 1 negocio, hasta 10 productos, 1 usuario, catálogo con botón de WhatsApp y ventas, crédito y cobranza.\n"
    "• Estándar ($299/mes): 1 negocio, hasta 100 productos, 2 usuarios con roles, pagos en línea con tarjeta, OXXO y "
    "meses sin intereses (2% por venta en línea), WhatsApp con IA (paquetes de créditos) y resumen mensual con IA.\n"
    "• Pro ($499/mes, recomendado): hasta 2 negocios, hasta 2,000 productos y 5 usuarios por negocio, pagos en línea "
    "(1% por venta en línea), $100 MXN de créditos de IA al mes, punto de venta con impresora y cajón y resumen mensual con IA.\n"
    "Puedes empezar gratis y cambiar de plan cuando quieras."
)

ASESOR = "Te comunico con una persona de nuestro equipo para ayudarte mejor. En un momento te contestan. 🙌"

PLANTILLAS = {
    # --- Intenciones propias de InfiniStart ---
    "que_es_infinistart": "InfiniStart es una app para negocios: registras productos y ventas, vendes a crédito y "
                          "llevas la cobranza, compartes tu catálogo con botón de WhatsApp y, en los planes de pago, "
                          "cobras en línea y respondes WhatsApp con IA. Puedes empezar gratis.",
    "descargar_app": "Descarga InfiniStart en el App Store para iPhone. La versión para Android está en revisión en "
                     "Google Play y saldrá muy pronto. Más información en " + SITIO + ".",
    "ayuda_app": "¡Te ayudo! Dime qué quieres hacer (agregar productos, registrar una venta o un abono, compartir tu "
                 "catálogo, agregar usuarios) y te digo el paso a paso. Si algo no funciona, te paso con soporte.",
    "planes_precios": PLANES,
    "plan_gratis": "Sí, el plan Gratis cuesta $0 e incluye 1 negocio, hasta 10 productos, 1 usuario, catálogo con "
                   "botón de WhatsApp y ventas, crédito y cobranza. Puedes cambiar a un plan de pago cuando quieras.",
    "comparar_planes": "Estándar ($299/mes) es para 1 negocio con hasta 100 productos y 2 usuarios; cobra 2% por venta "
                       "en línea. Pro ($499/mes) es para hasta 2 negocios con 2,000 productos y 5 usuarios cada uno, cobra "
                       "1% por venta en línea, incluye $100 MXN de créditos de IA al mes y punto de venta con impresora y "
                       "cajón. ¿Cuántos negocios, productos y usuarios tienes? Así te recomiendo uno.",
    "contratar_plan": "Puedes contratar desde la app en Mi plan: elige Estándar o Pro y confirma con tu cuenta de Apple. "
                      "Los planes de pago estarán disponibles muy pronto en el App Store; mientras tanto puedes empezar gratis.",
    "administrar_suscripcion": "La suscripción se cobra a tu cuenta de Apple y se renueva cada mes, salvo que la canceles al "
                               "menos 24 horas antes de que termine el periodo. Puedes administrarla o cancelarla en Ajustes → "
                               "tu nombre → Suscripciones. Si cambiaste de celular, usa Restaurar compras en Mi plan.",
    "creditos_ia": "Los créditos de IA pagan las respuestas automáticas de WhatsApp de tu negocio. Cuando se terminan, la IA "
                   "deja de responder hasta que agregues más. El plan Pro incluye $100 MXN de créditos al mes, repartidos "
                   "entre tus negocios. Los paquetes de créditos estarán disponibles muy pronto.",
    "servicios": "Además de la app, en InfiniStart desarrollamos e implementamos software para tiendas, pymes, "
                 "corporativos y gobierno: inteligencia artificial, apps móviles, CRM, sistemas en la nube, punto de venta "
                 "y servicios de TI. Conoce más en " + SITIO + ".",
    "diagnostico_gratis": "¡Con gusto! Ofrecemos un diagnóstico gratuito para revisar tu negocio y proponerte una solución. "
                          "Compárteme tu nombre, tu negocio y qué te gustaría resolver, y un asesor te contacta para agendarlo.",
    "saludo": "¡Hola! Soy el asistente de InfiniStart 🤖. Puedo contarte sobre la app, los planes y precios, nuestros "
              "servicios o el diagnóstico gratuito. ¿En qué te ayudo?",
    "agradecimiento_despedida": "¡Con gusto! Gracias por escribir a InfiniStart. Aquí estamos para lo que necesites.",
    "fuera_de_alcance": ASESOR,
    # --- Intenciones de Bitext (cuentas, pagos, facturas, reembolsos, contacto) ---
    "check_cancellation_fee": "Cancelar no tiene costo. La suscripción se renueva cada mes; si la cancelas al menos 24 horas "
                              "antes de que termine el periodo, ya no se cobra el siguiente mes.",
    "check_invoice": "Puedes ver el historial de cobros de tu suscripción en tu cuenta de Apple. Si necesitas una factura, "
                     "dime y te paso con un asesor.",
    "get_invoice": "Para tu factura, envíanos tu RFC, razón social y correo, y un asesor te la hace llegar.",
    "check_payment_methods": "Los planes se pagan con tu cuenta de Apple (tarjeta o el método que tengas registrado). Para "
                             "tus clientes, los planes de pago aceptan tarjeta, OXXO y meses sin intereses.",
    "payment_issue": "Lamento el problema con tu pago. Revisa que tu método de pago en tu cuenta de Apple esté vigente. Si te "
                     "cobraron doble o no se activó tu plan, te paso con un asesor para revisarlo.",
    "check_refund_policy": "Las suscripciones se cobran a través de Apple, así que los reembolsos los revisa Apple en "
                           "reportaproblem.apple.com. Si tienes dudas, te ayudamos con el proceso.",
    "get_refund": "Puedes pedir el reembolso de tu suscripción en reportaproblem.apple.com. Si quieres, un asesor te guía.",
    "track_refund": "El estado de tu reembolso lo puedes ver en reportaproblem.apple.com; Apple suele avisar por correo.",
    "complaint": "Lamento mucho la experiencia. Te comunico con una persona de nuestro equipo para resolverlo. 🙏",
    "review": "¡Gracias! Tu opinión nos ayuda mucho. Puedes calificarnos en el App Store.",
    "contact_customer_service": "Puedes escribirnos aquí mismo, por WhatsApp o desde " + SITIO + ". Si lo prefieres, te paso con un asesor.",
    "contact_human_agent": ASESOR,
    "create_account": "Descarga InfiniStart, toca Crear cuenta y registra tu negocio. Empiezas con el plan Gratis.",
    "delete_account": "Puedes pedir que eliminemos tu cuenta y tus datos. Te paso con un asesor para confirmarlo; si tienes "
                      "un plan de pago, primero cancélalo en Ajustes → tu nombre → Suscripciones.",
    "edit_account": "Puedes cambiar tus datos y los de tu negocio desde el perfil en la app.",
    "recover_password": "En la pantalla de inicio de sesión toca ¿Olvidaste tu contraseña? y sigue las instrucciones de tu correo.",
    "registration_problems": "Lamento el problema. Revisa tu conexión y que el correo o número esté bien escrito. Si sigue "
                             "fallando, te paso con soporte.",
    "switch_account": "Cierra sesión desde el perfil de la app y entra con la otra cuenta.",
    "newsletter_subscription": "Listo, tomamos nota de tu preferencia sobre nuestras novedades y promociones.",
}


def responder(mensaje, modelo, umbral):
    """Clasifica el mensaje y regresa la respuesta del bot."""
    probas = modelo.predict_proba([mensaje])[0]
    i = probas.argmax()
    intencion, confianza = modelo.classes_[i], float(probas[i])
    # Pasa a un asesor si el tema no es de InfiniStart o si el modelo no está seguro
    if intencion == "fuera_de_alcance" or confianza < umbral:
        return {"intencion": intencion, "confianza": confianza, "respuesta": ASESOR, "a_asesor": True}
    a_asesor = intencion in ("contact_human_agent", "complaint")
    return {"intencion": intencion, "confianza": confianza, "respuesta": PLANTILLAS[intencion], "a_asesor": a_asesor}
