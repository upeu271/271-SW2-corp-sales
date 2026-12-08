package pe.edu.upeu.sales.exception;

import java.time.Instant;
import java.util.LinkedHashMap;
import java.util.Map;

import jakarta.servlet.http.HttpServletRequest;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;

/**
 * Cuerpo JSON único de todos los errores de la API: {timestamp, status, error, message, path}.
 * Lo usan los handlers de Spring MVC (GlobalExceptionHandler, ErroresHttpHandler) y los filtros de
 * Spring Security (RespuestaErrorJson), para que el frontend trate todos los errores igual.
 * Refactorización RF-01 (SW2, semana 8): antes el mismo formato se construía en dos lugares (CS-09).
 * respuesta() se agregó tras la medición «después»: RF-02 había dejado el método construir() repetido en los dos handlers.
 */
public final class CuerpoError {

    private CuerpoError() {
    }

    /** Devuelve un mapa mutable: los handlers de validación le agregan "errores" por campo. */
    public static Map<String, Object> crear(HttpStatus status, String mensaje, String path) {
        Map<String, Object> body = new LinkedHashMap<>();
        body.put("timestamp", Instant.now().toString());
        body.put("status", status.value());
        body.put("error", status.getReasonPhrase());
        body.put("message", mensaje);
        body.put("path", path);
        return body;
    }

    /** La respuesta completa que devuelven los handlers de Spring MVC. */
    public static ResponseEntity<Map<String, Object>> respuesta(HttpStatus status, String mensaje,
                                                                HttpServletRequest request) {
        return ResponseEntity.status(status).body(crear(status, mensaje, request.getRequestURI()));
    }
}
