libros={
    'L001': ['Sombras del Sur','A.Rojas','novela',2019,'AndePress',False],
    'L002': ['Phyton en Ruta','M.Diaz' , 'tecnología',2023,'Codebooks' , True],
    'L003': ['Mar y Viento' , 'C.Silva', 'poesía',2017,'Litoral',False],
    'L004': ['Historia Breve', 'J.Pérez','historia',2015,'Cronos', False],
    'L005': ['Munbdos Lejanos','L.Torres','ciencia ficcion',2021,'Orión', True],
    'L006': ['Cocina Simple','R.Soto','cocina',2018,'Sabores', False]
}
prestamos={
    'L001': [500,4],
    'L002': [700,0],
    'L003': [300,10],
    'L004': [400,2],
    'L005': [600,1],
    'L006': [350,6]
}
def agregar_libros(codigo, titulo, autor, genereo , año, editorial , es_novedad, precio_multa, copias_disponibles):
    dic:(codigo)={titulo,autor,genero,año,editorial,es_novedad}
def copias_genero(genero):
    género=input("Ingresa el nombre de un género literario: ").Upper()
def actualizar_multa(codigo,nueva_multa):
    print("g")
def buscar_codigo(codigo):
    print("g")
def eliminar_libro(codigo):
    print("g")
  
print("======MENÚ PRINCIPAL======")
print("1.Copias por género")
print("2.Búsqueda de libros por rango de multa")
print("3. Actualizar multa de libro")
print("4.Agregar libro")
print("5.Eliminar libro")
print("6.Salir")
print("==========================")
while True:
    opc=int(input("ingrese una opción: "))
    if opc==1:
        print("Copias")

    elif opc==2:
        print("Busqueda de libros")

        
    elif opc==3:
        print("Actualizar multa")

        
    elif opc==4:
        
        VarCodigo=input("Ingrese el codigo del libro: ")
             
        VarTitulo=input("Ingrese el titulo del libro: ")

        VarAutor=input("Ingrese el autor del libro: ")
            
        VarGenero=input("Ingrese el género literario del libro: ")

        VarAnio=int(input("Ingrese el año de publicación del libro: "))
           
        VarEditorial=input("Ingrese el editorial del libro: ")

        VarEs_novedad=input("Ingrese s/n si el libro es novedad: ")
        while True:
            try:
             VarPrecio_multa=int(input("Ingrese el precio de multa: "))
             if (VarPrecio_multa>0):
                break
             else:
                 print("Ingrese un precio mayor a 0 ")
            except ValueError:
                print("Error: Ingrese un número")
                break                   
                                
        while True:
            try:
             VarCopias_disponibles=int(input("Ingrese el número de copias: "))
             if (VarCopias_disponibles>=0):
                break
             else:
                 print("Ingrese un número valido")
            except ValueError:
                print("Error: Ingrese un número")
                break     
                                      
    elif opc==5:
        eliminar()
        
    elif opc==6:
        print("Programa Finalizado")
        break
      
    
    
