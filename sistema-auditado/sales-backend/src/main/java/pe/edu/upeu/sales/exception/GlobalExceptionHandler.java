package pe.edu.upeu.sales.exception;

import jakarta.servlet.http.HttpServletRequest;
import lombok.extern.slf4j.Slf4j;
import org.springframework.dao.DataIntegrityViolationException;
import org.slf4j.MDC;
import org.springframework.http.HttpStatus;
import org.springframework.http.HttpStatusCode;
import org.springframework.http.ResponseEntity;
import org.springframework.security.core.AuthenticationException;
import org.springframework.security.access.AccessDeniedException;
import org.springframework.web.ErrorResponse;
import org.springframework.web.bind.MethodArgumentNotValidException;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.RestControllerAdvice;

import java.util.LinkedHashMap;
import java.util.Map;

/**
 * Traduce las excepciones de NEGOCIO y de seguridad de todos los controllers a un cuerpo JSON uniforme
 * (CuerpoError): {timestamp, status, error, message, path} y, en errores de validación, "errores" por campo.
 * Los errores del protocolo HTTP (400 de parámetros, 404 de ruta, 405, 415) están en ErroresHttpHandler (RF-02).
 */
@Slf4j
@RestControllerAdvice
public class GlobalExceptionHandler {

    @ExceptionHandler(ResourceNotFoundException.class)
    public ResponseEntity<Map<String, Object>> handleNotFound(ResourceNotFoundException ex,
                                                              HttpServletRequest request) {
        return construir(HttpStatus.NOT_FOUND, ex.getMessage(), request);
    }

    @ExceptionHandler(ConflictException.class)
    public ResponseEntity<Map<String, Object>> handleConflict(ConflictException ex,
                                                              HttpServletRequest request) {
        return construir(HttpStatus.CONFLICT, ex.getMessage(), request);
    }

    /**
     * Red de seguridad: si una restricción de Oracle (UNIQUE, FK, CHECK) rechaza la operación
     * sin que el service lo haya previsto, se responde 409 sin exponer el ORA-xxxxx al cliente.
     */
    @ExceptionHandler(DataIntegrityViolationException.class)
    public ResponseEntity<Map<String, Object>> handleDataIntegrity(DataIntegrityViolationException ex,
                                                                   HttpServletRequest request) {
        log.warn("Restricción de base de datos violada: {}", ex.getMostSpecificCause().getMessage());
        return construir(HttpStatus.CONFLICT,
                "La operación entra en conflicto con los datos existentes", request);
    }

    @ExceptionHandler(MethodArgumentNotValidException.class)
    public ResponseEntity<Map<String, Object>> handleValidation(MethodArgumentNotValidException ex,
                                                                HttpServletRequest request) {
        Map<String, String> errores = new LinkedHashMap<>();
        ex.getBindingResult().getFieldErrors()
                .forEach(error -> errores.putIfAbsent(error.getField(), error.getDefaultMessage()));

        ResponseEntity<Map<String, Object>> respuesta =
                construir(HttpStatus.BAD_REQUEST, "Error de validación en los datos enviados", request);
        respuesta.getBody().put("errores", errores);
        return respuesta;
    }

    /** Regla de negocio sobre los parámetros (p. ej. rango de fechas al revés). */
    @ExceptionHandler(SolicitudInvalidaException.class)
    public ResponseEntity<Map<String, Object>> handleSolicitudInvalida(SolicitudInvalidaException ex,
                                                                       HttpServletRequest request) {
        return construir(HttpStatus.BAD_REQUEST, ex.getMessage(), request);
    }

    /**
     * Login o refresh fallidos (semana 10): BadCredentialsException y demás AuthenticationException
     * lanzadas DENTRO de un controller. Los 401 por token ausente o inválido no pasan por aquí: los
     * responde el filtro de Spring Security (JsonAuthenticationEntryPoint) con este mismo formato.
     */
    @ExceptionHandler(AuthenticationException.class)
    public ResponseEntity<Map<String, Object>> handleAuthentication(AuthenticationException ex,
                                                                    HttpServletRequest request) {
        return construir(HttpStatus.UNAUTHORIZED, ex.getMessage(), request);
    }

    /**
     * 403 lanzado DENTRO del controller o del service (p. ej. una regla de negocio "solo tus ventas").
     * Sin este handler, el de Exception de abajo lo convertiría en un 500.
     */
    @ExceptionHandler(AccessDeniedException.class)
    public ResponseEntity<Map<String, Object>> handleAccessDenied(AccessDeniedException ex,
                                                                  HttpServletRequest request) {
        return construir(HttpStatus.FORBIDDEN, "No tienes permiso para esta operación", request);
    }

    /**
     * Semana 14: la ÚLTIMA red. Cualquier otra excepción:
     * - Si es una excepción de Spring MVC que ya sabe su código (implementa ErrorResponse: 406, 413...),
     *   se respeta ese código con el mismo formato.
     * - Si no, es un error NUESTRO (un bug): se registra con el stack trace y al cliente solo le llega un
     *   500 genérico con el traceId para buscarlo en el log. Antes respondía el /error de Spring Boot, que
     *   en desarrollo (DevTools) incluye el stack trace completo en la respuesta.
     */
    @ExceptionHandler(Exception.class)
    public ResponseEntity<Map<String, Object>> handleInesperado(Exception ex, HttpServletRequest request) {
        if (ex instanceof ErrorResponse conocido) {
            HttpStatusCode codigo = conocido.getStatusCode();
            String detalle = conocido.getBody().getDetail();
            HttpStatus status = HttpStatus.resolve(codigo.value());
            return construir(status == null ? HttpStatus.INTERNAL_SERVER_ERROR : status,
                    detalle == null ? "No se pudo procesar la petición" : detalle, request);
        }
        String traza = MDC.get("traceId");
        log.error("Error inesperado en {} {}", request.getMethod(), request.getRequestURI(), ex);
        return construir(HttpStatus.INTERNAL_SERVER_ERROR, "Error interno del servidor"
                + (traza == null ? "" : ". Código de traza: " + traza), request);
    }

    private ResponseEntity<Map<String, Object>> construir(HttpStatus status, String mensaje,
                                                          HttpServletRequest request) {
        return ResponseEntity.status(status).body(CuerpoError.crear(status, mensaje, request.getRequestURI()));
    }
}
