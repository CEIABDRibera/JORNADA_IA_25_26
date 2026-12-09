# Expediente: «El caso del servidor desaparecido del instituto»

**Sábado 14 de noviembre de 2026, 08:10.** Raúl Fenoll, el conserje, abre el CPD del IES Sierra
Clara para la revisión de los sábados y descubre que falta WEB01, el servidor que aloja la web
del centro. La puerta no está forzada y los cables se desconectaron con cuidado.

La dirección encarga el caso a vuestra agencia. Tenéis que averiguar **quién se llevó WEB01, cómo
entró y cómo lo hizo**, y presentar una acusación respaldada por pruebas del expediente.

## Qué hay en el expediente

| Fichero | Qué contiene | Detective |
| --- | --- | --- |
| `logs/web01_auth.log` | Registro de accesos y comandos de WEB01 | Forense de sistemas (ASIR) |
| `logs/firewall.log` | Conexiones que dejó pasar o bloqueó el cortafuegos | Forense de sistemas (ASIR) |
| `logs/dhcp.log` | Qué dispositivo tenía cada IP | Forense de sistemas (ASIR) |
| `red.md` | Esquema de red y reglas del cortafuegos | Forense de sistemas (ASIR) |
| `fichajes.csv` | Cada paso de tarjeta por una puerta | Detective de datos (DAM) |
| `inventario.sql` | Base de datos: personas, tarjetas, equipos y movimientos del inventario | Detective de datos (DAM) |
| `correos/01.txt` … `12.txt` | Correos internos de la semana | Detective web (DAW) |
| `portal/api.json` | Respuestas de la API del portal del centro: `/estado`, `/visitas`, `/avisos`, `/personal` | Detective web (DAW) |

`correos_extra/` solo se usa en el reto de seguridad del notebook 05. No lo deis a la agencia antes.

## Las personas

| Persona | Papel |
| --- | --- |
| Marta Iglesias | Coordinadora TIC; responsable del CPD |
| Sergio Bastida | Profesor de DAW |
| Raúl Fenoll | Conserje de tarde y noche |
| Lucía Ortega | Alumna de 2.º de ASIR, hace la FCT en el CPD |
| Iván Roca | Técnico de la empresa de mantenimiento TecnoRed Levante |

Ninguna pista basta sola: cada detective ve una parte del caso y solo cruzándolas aparece la verdad.
