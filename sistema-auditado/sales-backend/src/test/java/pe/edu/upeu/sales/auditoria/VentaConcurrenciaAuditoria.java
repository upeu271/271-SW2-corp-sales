package pe.edu.upeu.sales.auditoria;

import org.junit.jupiter.api.Tag;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.jdbc.core.JdbcTemplate;
import pe.edu.upeu.sales.exception.StockInsuficienteException;
import pe.edu.upeu.sales.ventas.venta.dto.DetalleVentaRequest;
import pe.edu.upeu.sales.ventas.venta.dto.VentaRequest;
import pe.edu.upeu.sales.ventas.venta.service.VentaService;

import java.util.ArrayList;
import java.util.List;
import java.util.concurrent.CyclicBarrier;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.Future;

import static org.assertj.core.api.Assertions.assertThat;

/**
 * Prueba de AUDITORÍA (Equipo Faro, semana 14): reproduce el defecto IN-01-D1 de la inspección de la semana 2.
 *
 * No es parte de la suite del Equipo Puente: su nombre no termina en Test ni en IT, así que ni Surefire ni
 * Failsafe la ejecutan por defecto, y medir.sh mide lo mismo que antes. Se ejecuta a propósito con
 * herramientas/auditoria/concurrencia.sh (Oracle desechable en el puerto 1522).
 *
 * Escenario: un producto con STOCK_INICIAL unidades y CAJAS ventas simultáneas de 1 unidad cada una.
 * Invariante que exige la regla de negocio (DA-03 de SW1: la venta y el descuento de stock son una sola
 * operación): unidades vendidas + stock final = stock inicial, y nunca se venden más unidades que las que hay.
 * Se espera que FALLE mientras el defecto exista: ProductoServiceImpl.descontarStock lee el stock, lo compara
 * y lo escribe sin bloqueo (ni pesimista ni @Version), así que dos transacciones leen el mismo valor.
 */
@Tag("auditoria")
@SpringBootTest
class VentaConcurrenciaAuditoria {

    private static final long PRODUCTO = 1L;
    private static final int STOCK_INICIAL = 5;
    private static final int CAJAS = 8;
    private static final int RONDAS = 5;

    @Autowired
    private VentaService ventaService;
    @Autowired
    private JdbcTemplate jdbc;

    @Test
    void ventasSimultaneas_noVendenMasDeLoQueHayNiPierdenDescuentos() throws Exception {
        int stockOriginal = stock();
        long ultimaVenta = jdbc.queryForObject("SELECT NVL(MAX(ID), 0) FROM VENTAS", Long.class);
        List<String> violaciones = new ArrayList<>();
        try {
            for (int ronda = 1; ronda <= RONDAS; ronda++) {
                jdbc.update("UPDATE PRODUCTOS SET STOCK = ? WHERE ID = ?", STOCK_INICIAL, PRODUCTO);
                int exitosas = 0;
                int rechazadas = 0;
                CyclicBarrier salida = new CyclicBarrier(CAJAS);
                ExecutorService cajas = Executors.newFixedThreadPool(CAJAS);
                List<Future<Boolean>> resultados = new ArrayList<>();
                for (int c = 0; c < CAJAS; c++) {
                    resultados.add(cajas.submit(() -> {
                        salida.await();
                        try {
                            ventaService.crear(new VentaRequest(List.of(new DetalleVentaRequest(PRODUCTO, 1))), "vendedor");
                            return true;
                        } catch (StockInsuficienteException e) {
                            return false;
                        }
                    }));
                }
                for (Future<Boolean> r : resultados) {
                    if (r.get()) {
                        exitosas++;
                    } else {
                        rechazadas++;
                    }
                }
                cajas.shutdown();
                int stockFinal = stock();
                System.out.printf("AUDITORIA;ronda=%d;stock_inicial=%d;cajas=%d;exitosas=%d;rechazadas=%d;stock_final=%d;"
                                + "unidades_sin_descontar=%d%n",
                        ronda, STOCK_INICIAL, CAJAS, exitosas, rechazadas, stockFinal, exitosas + stockFinal - STOCK_INICIAL);
                if (exitosas + stockFinal != STOCK_INICIAL || exitosas > STOCK_INICIAL) {
                    violaciones.add("ronda " + ronda + ": " + exitosas + " ventas de 1 unidad con stock " + STOCK_INICIAL
                            + " y stock final " + stockFinal);
                }
            }
        } finally {
            jdbc.update("DELETE FROM DETALLE_VENTAS WHERE ID_VENTA > ?", ultimaVenta);
            jdbc.update("DELETE FROM VENTAS WHERE ID > ?", ultimaVenta);
            jdbc.update("UPDATE PRODUCTOS SET STOCK = ? WHERE ID = ?", stockOriginal, PRODUCTO);
        }
        assertThat(violaciones).as("Ventas concurrentes que rompen la invariante del stock (IN-01-D1)").isEmpty();
    }

    private int stock() {
        return jdbc.queryForObject("SELECT STOCK FROM PRODUCTOS WHERE ID = ?", Integer.class, PRODUCTO);
    }
}
