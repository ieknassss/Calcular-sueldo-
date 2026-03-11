

TSS = 0.0591          # Seguridad social (AFP + SFS)
BONO_PORCENTAJE = 0.10 # Bonificación ejemplo 10%

# ----------- DATOS DEL EMPLEADO -----------

print("\n===================================")
print("   SISTEMA DE CALCULO DE SUELDO")
print("===================================\n")

nombre = input("Ingrese el nombre del empleado: ")
edad = int(input("Ingrese la edad del empleado: "))

sueldo_bruto = float(input("Ingrese el sueldo bruto mensual: "))

# Validación del sueldo
if sueldo_bruto <= 0:
    print("Error: El sueldo debe ser mayor que 0.")

else:

    # ----------- SEGURIDAD SOCIAL -----------

    descuento_tss = sueldo_bruto * TSS

    # ----------- CALCULO ISR -----------

    sueldo_anual = sueldo_bruto * 12

    if sueldo_anual <= 416220:
        isr_anual = 0

    elif sueldo_anual <= 624329:
        excedente = sueldo_anual - 416220
        isr_anual = excedente * 0.15

    elif sueldo_anual <= 867123:
        excedente = sueldo_anual - 624329
        isr_anual = 31216 + (excedente * 0.20)

    else:
        excedente = sueldo_anual - 867123
        isr_anual = 79776 + (excedente * 0.25)

    isr_mensual = isr_anual / 12

    # ----------- BONIFICACION -----------

    bonificacion = 0

    resp_bono = input("\n¿Recibió bonificación este mes? (si/no): ")

    if resp_bono.lower() == "si":

        anos = int(input("¿Cuántos años tiene en la empresa?: "))

        if anos >= 1:
            bonificacion = sueldo_bruto * BONO_PORCENTAJE
        else:
            print("No aplica bonificación por tener menos de 1 año.")

    # ----------- DOBLE SUELDO -----------

    doble_sueldo = 0

    resp_doble = input("\n¿Este mes recibe doble sueldo? (si/no): ")

    if resp_doble.lower() == "si":
        doble_sueldo = sueldo_bruto

    # ----------- OTROS DESCUENTOS -----------

    otros_descuentos = float(input("\nIngrese otros descuentos: "))

    # ----------- CALCULO SUELDO NETO -----------

    sueldo_neto = sueldo_bruto - descuento_tss - isr_mensual - otros_descuentos + bonificacion + doble_sueldo

    # ----------- RESULTADOS -----------

    print("\n===================================")
    print("        RESULTADOS DEL SUELDO")
    print("===================================")

    print(f"\nEmpleado: {nombre}")
    print(f"Edad: {edad} años")

    print("\n---------- INGRESOS ----------")
    print(f"Sueldo Bruto: RD$ {sueldo_bruto:.2f}")
    print(f"Bonificación: RD$ {bonificacion:.2f}")
    print(f"Doble Sueldo: RD$ {doble_sueldo:.2f}")

    print("\n---------- DESCUENTOS ----------")
    print(f"Seguridad Social (TSS): RD$ {descuento_tss:.2f}")
    print(f"ISR Mensual: RD$ {isr_mensual:.2f}")
    print(f"Otros Descuentos: RD$ {otros_descuentos:.2f}")

    print("\n===================================")
    print(f"SUELDO NETO FINAL: RD$ {sueldo_neto:.2f}")
    print("===================================\n")