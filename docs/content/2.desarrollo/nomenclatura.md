---
title: Nomenclatura
description: Definición y propuestas de nomenclatura para las rutas de transporte público.
navigation:
  icon: i-lucide-letters
---

# Nomenclatura

Definición actual de ruta

- Por concesión
- Dividida en ramales

**Nueva definición de ruta**

Cuando cumplen estar características tienen un código único:

Partes de la nomenclatura:

- `Li`: Identificador de provincia
- `D*`: Identificador numérico
- `Lf`: Modificador

`Li` + `D*` son el "código raíz".

- Una secuencia fija de paradas en dos direcciones (sentidos)
- Dos o más rutas que conectan los mismos distritos reciben el mismo código raíz
- Modificaciones de esa secuencia que conectan los mismos distritos reciben un modificador (una letra al final del código)
- No necesariamente comparten el mismo recorrido (trayectoria)

Criterios de desempate:

## Tipos de rutas

### 1. Capital a cantón cabecera de provincia

| Elemento alfanumérico | Significado                  |
| --------------------- | ---------------------------- |
| `[L]`                 | Identificador de provincia   |
| `1`                   | Cantón cabecera de provincia |

Ejemplos:

| Nombre                | Código |
| --------------------- | ------ |
| San José - Alajuela   | A1     |
| San José - Cartago    | C1     |
| San José - Heredia    | H1     |
| San José - Liberia    | G1     |
| San José - Puntarenas | P1     |
| San José - Limón      | L1     |

### 2. Capital a distrito cabecera de cantón

| Elemento alfanumérico | Significado                          |
| --------------------- | ------------------------------------ |
| `[L]`                 | Letra identificadora de provincia    |
| `[D]` / `[DD]`        | Número de cantón dentro de provincia |

Ejemplos:

| Nombre               | Código |
| -------------------- | ------ |
| San José - Nicoya    | G2     |
| San José - Turrialba | C5     |
| San José - Upala     | A13    |

Conflictos:

### 3. Capital a distrito

| Elemento alfanumérico | Significado                          |
| --------------------- | ------------------------------------ |
| `L`                   | Letra identificadora de provincia    |
| `D` / `DD`            | Número de cantón dentro de provincia |
| `D` / `DD`            | Número de distrito dentro de cantón  |

Ejemplos:

| Nombre                              | Código |
| ----------------------------------- | ------ |
| San José - La Fortuna de San Carlos | A107   |

### 4. Cantón cabecera de provincia a cantón dentro o fuera de la provincia

| Elemento alfanumérico | Significado                          |
| --------------------- | ------------------------------------ |
| `[L]`                 | Letra identificadora de provincia    |
| `1`                   | Cantón cabecera de provincia         |
| `0` / `00`            | Desambiguador                        |
| `[D]` / `[DD]`        | Número de cantón dentro de provincia |

Ejemplos:

| Nombre              | Código |
| ------------------- | ------ |
| Puntarenas - Quepos | P16    |
| Alajuela - Grecia   | A103   |
| Alajuela - Palmares | A1007  |

### 5. Cantón cabecera de provincia a distrito dentro o fuera del cantón o la provincia

| Elemento alfanumérico | Significado                          |
| --------------------- | ------------------------------------ |
| `[L]`                 | Letra identificadora de provincia    |
| `1`                   | Cantón cabecera de provincia         |
| `[D]` / `[DD]`        | Número de cantón dentro de provincia |
| `[D]` / `[DD]`        | Número de distrito dentro de cantón  |

Ejemplos:

| Nombre               | Código |
| -------------------- | ------ |
| Liberia - Cabo Velas | G138   |

### 6. Distrito cabecera de cantón a distrito ()

| Elemento alfanumérico | Significado                          |
| --------------------- | ------------------------------------ |
| `[L]`                 | Letra identificadora de provincia    |
| `[D]` / `[DD]`        | Número de cantón dentro de provincia |
| `0` / `00`            | Desambiguador                        |
| `[D]` / `[DD]`        | Número de distrito dentro de cantón  |

Ejemplos:

| Nombre          | Código |
| --------------- | ------ |
| Nicoya - Sámara | G205   |
| Nicoya - Nosara | G206   |

### 7. Cantón a cantón dentro o fuera de la provincia

| Elemento alfanumérico | Significado                          |
| --------------------- | ------------------------------------ |
| `[L]`                 | Letra identificadora de provincia    |
| `[D]` / `[DD]`        | Número de cantón dentro de provincia |
| `[D]` / `[DD]`        | Número de cantón dentro de provincia |

Ejemplos:

| Nombre            | Código |
| ----------------- | ------ |
| Nicoya - Hojancha | G211   |

### 8. Barrio cabecera de distrito a barrio cabecera de distrito

| Elemento alfanumérico | Significado                          |
| --------------------- | ------------------------------------ |
| `[L]`                 | Letra identificadora de provincia    |
| `[D]` / `[DD]`        | Número de cantón dentro de provincia |
| `[D]` / `[DD]`        | Número de distrito dentro de cantón  |
| `[D]` / `[DD]`        | Número de distrito dentro de cantón  |

Ejemplos:

| Nombre                  | Código |
| ----------------------- | ------ |
| San Gabriel - Monterrey | M646   |

### 9. Interdistrital (sin ejemplos)

### 10. Distrito a barrio o referencia (Liberia - Aeropuerto Daniel Oduber (LIR) / San Ignacio - Monte Redondo)

### 11. Otros

### Desambiguación de casos interesantes

- San José - Sámara: G25
- Nicoya - Sámara: G205
- Liberia - Sámara: G125

```mermaid
flowchart TD
    C[Capital]
    CCP[Cantón cabecera de provincia]
    DCC[Distrito cabecera de cantón]
    BCD[Barrio cabecera de distrito]
    OD[Otro distrito]
    T[Cantón]
    OT[Otro cantón]
    B[Barrio]

    C --1. San José - Liberia (G1)--> CCP
    C --2. San José - Nicoya (G2)--> DCC
    C --3. San José - San Gabriel (M64)--> BCD
    CCP --4. Puntarenas - Quepos (P16)--> T
    CCP --5. Liberia - Cabo Velas (G138)--> BCD
    DCC --6. Nicoya - Sámara (G205)--> BCD
    T --7. Nicoya - Hojancha (G211)--> OT
    BCD --8. San Gabriel - Monterrey (M646)--> OD
    OD --9--> OD
    BCD --10--> B

```

## Nombre largo de ruta

Nombre de ruta: `distrito/barrio origen` - `distrito/barrio destino` (`modificador`)

- San José - Pavas (Lomas)
- San José - Pavas (Boulevar)
- San José - Pavas (Zona 1)
- San José - Pavas (Zona 2)
- San José - Pavas (Hospital)
- San José - Aeropuerto Tobías Bolaños (SYQ)
- San Ignacio - Monte Redondo

Nombre `distrito/barrio`:

- Si es distrito central de cantón central: Heredia (Heredia de Heredia de Heredia)
- Si distrito: solo nombre excepto si hay desambiguación (San Juan de Tibás y San Juan de La Unión)
- Aeropuerto: nombre + código de aeropuerto IATA (LIR / SJO / SYQ, etc.)
- La ruta con más viajes tiene la menor nomenclatura (inspirado en codificación de Huffmann)

```mermaid
    C4Component
    title Component diagram for Internet Banking System - API Application

    Container(spa, "Single Page Application", "javascript and angular", "Provides all the internet banking functionality to customers via their web browser.")
    Container(ma, "Mobile App", "Xamarin", "Provides a limited subset to the internet banking functionality to customers via their mobile device.")
    ContainerDb(db, "Database", "Relational Database Schema", "Stores user registration information, hashed authentication credentials, access logs, etc.")
    System_Ext(mbs, "Mainframe Banking System", "Stores all of the core banking information about customers, accounts, transactions, etc.")

    Container_Boundary(api, "API Application") {
        Component(sign, "Sign In Controller", "MVC Rest Controller", "Allows users to sign in to the internet banking system")
        Component(accounts, "Accounts Summary Controller", "MVC Rest Controller", "Provides customers with a summary of their bank accounts")
        Component(security, "Security Component", "Spring Bean", "Provides functionality related to singing in, changing passwords, etc.")
        Component(mbsfacade, "Mainframe Banking System Facade", "Spring Bean", "A facade onto the mainframe banking system.")

        Rel(sign, security, "Uses")
        Rel(accounts, mbsfacade, "Uses")
        Rel(security, db, "Read & write to", "JDBC")
        Rel(mbsfacade, mbs, "Uses", "XML/HTTPS")
    }

    Rel_Back(spa, sign, "Uses", "JSON/HTTPS")
    Rel(spa, accounts, "Uses", "JSON/HTTPS")

    Rel(ma, sign, "Uses", "JSON/HTTPS")
    Rel(ma, accounts, "Uses", "JSON/HTTPS")

    UpdateRelStyle(spa, sign, $offsetY="-40")
    UpdateRelStyle(spa, accounts, $offsetX="40", $offsetY="40")

    UpdateRelStyle(ma, sign, $offsetX="-90", $offsetY="40")
    UpdateRelStyle(ma, accounts, $offsetY="-40")

        UpdateRelStyle(sign, security, $offsetX="-160", $offsetY="10")
        UpdateRelStyle(accounts, mbsfacade, $offsetX="140", $offsetY="10")
        UpdateRelStyle(security, db, $offsetY="-40")
        UpdateRelStyle(mbsfacade, mbs, $offsetY="-40")
```
