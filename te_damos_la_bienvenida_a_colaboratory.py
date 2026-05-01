class Estudiante:
    def __init__(self, nombre, apellido, cedula, email, semestre, materias):
        # Atributos privados (Encapsulados)
        self.__nombre = nombre
        self.__apellido = apellido
        self.__cedula = None     # Se inicializa vacío para ser validado por el setter
        self.__email = email
        self.__semestre = None   # Se inicializa vacío para ser validado por el setter
        self.__materias = materias

        # Llamamos a los setters para validar los datos que llegan al constructor
        self.cedula = cedula
        self.semestre = semestre

    # --- DECORADORES PARA CÉDULA ---
    @property
    def cedula(self):
        return self.__cedula

    @cedula.setter
    def cedula(self, valor):
        # Convertimos a string para validar longitud y contenido
        val_str = str(valor)
        if len(val_str) == 10 and val_str.isdigit():
            self.__cedula = val_str
        else:
            print(f"ERROR: La cédula '{valor}' no es válida. Debe tener 10 dígitos y solo números.")
            self.__cedula = "ERROR_VAL"

    # --- DECORADORES PARA SEMESTRE ---
    @property
    def semestre(self):
        return self.__semestre

    @semestre.setter
    def semestre(self, valor):
        # Validamos que sea un número entre 1 y 9
        if isinstance(valor, int) and 1 <= valor <= 9:
            self.__semestre = valor
        else:
            print(f"ERROR: El semestre '{valor}' no es válido. Debe ser un número entre 1 y 9.")
            self.__semestre = 0

    # --- RESTO DE GETTERS ---
    @property
    def nombre(self): return self.__nombre
    @property
    def apellido(self): return self.__apellido
    @property
    def email(self): return self.__email
    @property
    def materias(self): return self.__materias

    # --- MÉTODO STR CORREGIDO ---
    def __str__(self):
        """
        Retorna un diccionario limpio con los atributos de la instancia.
        """
        # Creamos el diccionario manualmente para evitar el Name Mangling (_Empleado__)
        return str({
            "nombre": self.__nombre,
            "apellido": self.__apellido,
            "cedula": self.__cedula,
            "email": self.__email,
            "semestre": self.__semestre,
            "materias": self.__materias
        })

# --- PRUEBA DE FUNCIONAMIENTO ---

# Ejemplo 1: Datos correctos
emp_ok = Empleado("Juan", "Pérez", "0987654321", "juan@mail.com", 5, ["Python", "Bases de Datos"])
print("Empleado 1 (Datos OK):")
print(emp_ok)

# Ejemplo 2: Datos incorrectos (Cédula corta y semestre fuera de rango)
print("\n--- Intento con errores ---")
emp_error = Empleado("Ana", "Soto", "123", "ana@mail.com", 15, ["Redes"])
print("Empleado 2 (Con Errores):")
print(emp_error)

# Ejemplo 3: Modificación mediante Setter
print("\n--- Corrigiendo datos mediante Setters ---")
emp_error.cedula = "1725489630"
emp_error.semestre = 8
print(emp_error)
