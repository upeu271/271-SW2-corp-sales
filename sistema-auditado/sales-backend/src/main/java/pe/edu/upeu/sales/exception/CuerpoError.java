package pe.edu.upeu.sales.exception;

import java.time.Instant;
import java.util.LinkedHashMap;
import java.util.Map;

import org.springframework.http.HttpStatus;

/**
 * Cuerpo JSON único de todos los errores de la API: {timestamp, status, error, message, path}.
 * Lo usan los handlers de Spring MVC (GlobalExceptionHandler, ErroresHttpHandler) y los filtros de
 * Spring Security (RespuestaErrorJson), para que el frontend trate todos los errores igual.
 * Refactorización RF-01 (SW2, semana 8): antes el mismo formato se construía en dos lugares (CS-09).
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
}
