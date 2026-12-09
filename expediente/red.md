# Esquema de red del IES Sierra Clara

| VLAN | Uso | Rango | Quién se conecta |
| --- | --- | --- | --- |
| 10 | Aulas | 10.0.10.0/24 | Equipos de las aulas (AULA24-PC03 = 10.0.10.23) |
| 20 | Mantenimiento e invitados | 10.0.20.0/24 | Portátiles de empresas externas, por DHCP |
| 30 | Servidores (CPD) | 10.0.30.0/24 | WEB01 = 10.0.30.5, NAS01 = 10.0.30.10 |
| 40 | Wi-Fi de profesorado | 10.0.40.0/24 | Portátiles y móviles del profesorado |

Reglas del cortafuegos FW01 que afectan a WEB01:

- `aulas-asir-ssh`: el aula 2.4 (VLAN 10) puede entrar por SSH a WEB01.
- `mantenimiento-ssh`: la VLAN 20 puede entrar por SSH a WEB01 (cuenta `mant_tecnored`).
- `nas-solo-servidores`: solo la VLAN 30 llega al NAS (copias de seguridad).
- La web (puerto 443) está abierta a todo el centro.

Puertas con lector de tarjeta: principal, muelle de carga, CPD, edificio B y aula 2.4.
El muelle de carga da al aparcamiento trasero y está junto al pasillo técnico que lleva al CPD.
