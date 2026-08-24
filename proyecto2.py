#EJERCICIO 01

print("===========================================");
print("\tSISTEMA DE CONTROL DE NOTAS");
print("===========================================");

suma_notas=0
cantidad_cursos=0
nota_max=-1
nota_min=21
curso_mayor=""
curso_menor=""
continuar="s"
reporte_notas=""

while continuar.lower()=="s":
    print("Curso Nro", (cantidad_cursos+1));
    curso=input("Ingresar curso: ")
    nota=float(input("Ingresar nota[0-20]: "))
    if nota<0 or nota>20 or curso=="":
        print("Error: La nota es entre 0 y 20 y el curso no puede estar vacío!!!")
    else:
        suma_notas+=nota
        cantidad_cursos+=1
        reporte_notas+=f"{curso}: {nota}\n"
        #nota maxima
        if nota>nota_max:
            nota_max=nota
            curso_mayor=curso
        #nota minima
        if nota<nota_min:
            nota_min=nota
            curso_menor=curso
        print("Registro exitoso...!!!!:)")
    continuar=input("Desea continuar (s/n): ")
print("*************************************");
print("\tREPORTE DE NOTAS");
print("*************************************");
promedio=suma_notas/cantidad_cursos
print("Cursos:\n", reporte_notas)
print("Cursos Evaluados: ", cantidad_cursos);
print("Promedio: ", promedio);
print("La nota maxima: ", curso_mayor, " " , nota_max);
print("La nota minima: ", curso_menor, " " , nota_min);
if promedio>=13:
    print("Condición academica: APROBADO");
elif promedio>=10.5:
    print("Condición aacademica: RECUPERACIÓN");
else:
    print("Condición academica: DESAPROBADO");