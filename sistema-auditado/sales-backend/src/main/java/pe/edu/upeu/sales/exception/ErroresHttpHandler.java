package pe.edu.upeu.sales.exception;

import jakarta.servlet.http.HttpServletRequest;
import org.springframework.core.Ordered;
import org.springframework.core.annotation.Order;
import org.springframework.data.core.PropertyReferenceException;
import org.springframework.http.HttpMethod;
import org.springframework.http.HttpStatus;
import org.springframework.http.MediaType;
import org.springframework.http.ResponseEntity;
import org.springframework.http.converter.HttpMessageNotReadableException;
import org.springframework.web.HttpMediaTypeNotSupportedException;
import org.springframework.web.HttpRequestMethodNotSupportedException;
import org.springframework.web.bind.MissingServletRequestParameterException;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.RestControllerAdvice;
import org.springframework.web.method.annotation.HandlerMethodValidationException;
import org.springframework.web.method.annotation.MethodArgumentTypeMismatchException;
import org.springframework.web.servlet.resource.NoResourceFoundException;

import java.time.LocalDate;
import java.util.Arrays;
import java.util.LinkedHashMap;
import java.util.Map;
import java.util.Set;
import java.util.stream.Collectors;

/**
 * Errores del PROTOCOLO HTTP: la petición está mal formada antes de llegar a la lógica de negocio
 * (parámetros inválidos o ausentes, JSON ilegible, método, ruta o tipo de contenido equivocados).
 * Refactorización RF-02 (SW2, semana 8): se separaron de GlobalExceptionHandler, que concentraba
 * 16 handlers sin estado compartido (CS-02 acoplamiento, CS-07 cohesión, CS-08 tamaño).
 * HIGHEST_PRECEDENCE: Spring elige el primer @ControllerAdvice (por orden) que sepa manejar la excepción;
 * sin esta prioridad, el handler de Exception de GlobalExceptionHandler podría ganar y responder 500.
 */
@Order(Ordered.HIGHEST_PRECEDENCE)
@RestControllerAdvice
public class ErroresHttpHandler {

    /**
     * Un parámetro de la URL no se pudo convertir al tipo esperado: ?id=abc, ?desde=2026-13-45,
     * ?estado=PAGADA. Para fechas y enums se agrega una pista del formato o de los valores válidos.
     */
    @ExceptionHandler(MethodArgumentTypeMismatchException.class)
    public ResponseEntity<Map<String, Object>> handleTypeMismatch(MethodArgumentTypeMismatchException ex,
                                                                  HttpServletRequest request) {
        String mensaje = "El parámetro '" + ex.getName() + "' tiene un valor inválido: " + ex.getValue();
        Class<?> tipo = ex.getRequiredType();
        if (tipo == LocalDate.class) {
            mensaje += " (formato esperado: yyyy-MM-dd)";
        } else if (tipo != null && tipo.isEnum()) {
            mensaje += " (valores permitidos: " + Arrays.toString(tipo.getEnumConstants()) + ")";
        }
        return construir(HttpStatus.BAD_REQUEST, mensaje, request);
    }

    /** Falta un @RequestParam obligatorio (p. ej. /ventas/reporte sin ?desde=). */
    @ExceptionHandler(MissingServletRequestParameterException.class)
    public ResponseEntity<Map<String, Object>> handleMissingParam(MissingServletRequestParameterException ex,
                                                                  HttpServletRequest request) {
        return construir(HttpStatus.BAD_REQUEST,
                "Falta el parámetro obligatorio '" + ex.getParameterName() + "'", request);
    }

    /**
     * Restricciones de Bean Validation puestas directamente sobre parámetros del controller
     * (@PositiveOrZero int umbral, @Min/@Max int limite). Mismo formato que los errores del cuerpo.
     */
    @ExceptionHandler(HandlerMethodValidationException.class)
    public ResponseEntity<Map<String, Object>> handleMethodValidation(HandlerMethodValidationException ex,
                                                                      HttpServletRequest request) {
        Map<String, String> errores = new LinkedHashMap<>();
        ex.getParameterValidationResults().forEach(resultado -> resultado.getResolvableErrors()
                .forEach(error -> errores.putIfAbsent(resultado.getMethodParameter().getParameterName(),
                        error.getDefaultMessage())));

        ResponseEntity<Map<String, Object>> respuesta =
                construir(HttpStatus.BAD_REQUEST, "Error de validación en los parámetros", request);
        respuesta.getBody().put("errores", errores);
        return respuesta;
    }

    /** ?sort=campoQueNoExiste: Spring Data no encuentra el atributo en la entidad. */
    @ExceptionHandler(PropertyReferenceException.class)
    public ResponseEntity<Map<String, Object>> handlePropertyReference(PropertyReferenceException ex,
                                                                       HttpServletRequest request) {
        return construir(HttpStatus.BAD_REQUEST,
                "No se puede ordenar ni filtrar por '" + ex.getPropertyName() + "'", request);
    }

    @ExceptionHandler(HttpMessageNotReadableException.class)
    public ResponseEntity<Map<String, Object>> handleNotReadable(HttpMessageNotReadableException ex,
                                                                 HttpServletRequest request) {
        return construir(HttpStatus.BAD_REQUEST, "El cuerpo de la petición no es un JSON válido", request);
    }

    /**
     * Método HTTP equivocado (p. ej. POST /ventas/1/anular, que es PATCH). Sin este handler responde
     * el /error de Spring Boot y, con DevTools en dev, incluye el stack trace completo en "trace".
     * Se agrega la cabecera Allow con los métodos que sí acepta la ruta.
     */
    @ExceptionHandler(HttpRequestMethodNotSupportedException.class)
    public ResponseEntity<Map<String, Object>> handleMethodNotSupported(HttpRequestMethodNotSupportedException ex,
                                                                        HttpServletRequest request) {
        Set<HttpMethod> permitidos = ex.getSupportedHttpMethods() == null ? Set.of() : ex.getSupportedHttpMethods();
        String lista = permitidos.stream().map(HttpMethod::name).collect(Collectors.joining(", "));
        Map<String, Object> body = construir(HttpStatus.METHOD_NOT_ALLOWED,
                "El método " + ex.getMethod() + " no está permitido en esta ruta; usa " + lista, request).getBody();
        return ResponseEntity.status(HttpStatus.METHOD_NOT_ALLOWED)
                .allow(permitidos.toArray(HttpMethod[]::new))
                .body(body);
    }

    /**
     * Ruta inexistente (p. ej. /api/v1/noexiste). Igual que el 405 de la semana 9: sin este handler
     * responde el /error de Spring Boot con el stack trace completo (DevTools).
     */
    @ExceptionHandler(NoResourceFoundException.class)
    public ResponseEntity<Map<String, Object>> handleNoResource(NoResourceFoundException ex,
                                                                HttpServletRequest request) {
        return construir(HttpStatus.NOT_FOUND, "No existe la ruta " + request.getMethod() + " "
                + request.getRequestURI(), request);
    }

    /**
     * Semana 14: Content-Type equivocado (p. ej. un formulario o texto plano en lugar de JSON). Sin este
     * handler respondía el /error de Spring Boot: {"status":415,"error":"Unsupported Media Type"} SIN "message",
     * y el frontend mostraba su mensaje genérico.
     */
    @ExceptionHandler(HttpMediaTypeNotSupportedException.class)
    public ResponseEntity<Map<String, Object>> handleMediaType(HttpMediaTypeNotSupportedException ex,
                                                               HttpServletRequest request) {
        MediaType tipo = ex.getContentType();
        String recibido = tipo == null ? "(ninguno)" : tipo.getType() + "/" + tipo.getSubtype();   // sin ";charset=..."
        return construir(HttpStatus.UNSUPPORTED_MEDIA_TYPE, "El tipo de contenido " + recibido
                + " no está soportado; envía " + MediaType.APPLICATION_JSON_VALUE, request);
    }

    private ResponseEntity<Map<String, Object>> construir(HttpStatus status, String mensaje,
                                                          HttpServletRequest request) {
        return ResponseEntity.status(status).body(CuerpoError.crear(status, mensaje, request.getRequestURI()));
    }
}
