# ====================================================
# Nombre del algoritmo: Calculadora basica
# Autor: Alexis Omar Ramírez López
# Fecha: 27-oct-2025
# Descripción: Emulador de calculadora con operaciones basica
# Versión: 1.0
# Entorno: Python
#====================================================
class Calculadora:
    def __init__(self, numero1=0, numero2=0):
        """
        Constructor de la clase Calculadora
        Inicializa los números y el historial de operaciones
        """
        self._numero1 = numero1
        self._numero2 = numero2
        self._historial = []
    
    """--- PROPIEDADES (GETTERS Y SETTERS) ---"""
    @property
    def numero1(self):
        """Getter para numero1 - retorna el valor actual"""
        return self._numero1
    
    @numero1.setter
    def numero1(self, nuevo_numero1):
        """Setter para numero1 - valida que sea número"""
        if type(nuevo_numero1) in (int, float):
            self._numero1 = nuevo_numero1
        else:
            raise ValueError("Debe ser un número")
    
    @property
    def numero2(self):
        """Getter para numero2 - retorna el valor actual"""
        return self._numero2
    
    @numero2.setter
    def numero2(self, nuevo_numero2):
        """Setter para numero2 - valida que sea número"""
        if type(nuevo_numero2) in (int, float):
            self._numero2 = nuevo_numero2
        else:
            raise ValueError("Debe ser un número")
    
    """--- OPERACIONES MATEMÁTICAS ---"""
    def sumar(self):
        """Realiza la operación de SUMA entre numero1 y numero2"""
        resultado = self._numero1 + self._numero2
        self._registrar_operacion('+', resultado)
        return resultado
    
    def restar(self):
        """Realiza la operación de RESTA entre numero1 y numero2"""
        resultado = self._numero1 - self._numero2
        self._registrar_operacion('-', resultado)
        return resultado
    
    def multiplicar(self):
        """Realiza la operación de MULTIPLICACIÓN entre numero1 y numero2"""
        resultado = self._numero1 * self._numero2
        self._registrar_operacion('*', resultado)
        return resultado
    
    def dividir(self):
        """Realiza la operación de DIVISIÓN entre numero1 y numero2"""
        if self._numero2 == 0:
            raise ValueError("No se puede dividir entre cero")
        resultado = self._numero1 / self._numero2
        self._registrar_operacion('/', resultado)
        return resultado
    
    """--- MÉTODO PRIVADO PARA REGISTRO EN HISTORIAL ---"""
    def _registrar_operacion(self, operador, resultado):
        """
        Método privado para registrar operaciones en el historial
        """
        operacion_str = f"{self._numero1} {operador} {self._numero2}"
        self._historial.append({
            'operacion': operacion_str,
            'resultado': resultado
        })
    
    """--- VISUALIZACIÓN DEL HISTORIAL ---"""
    def ver_historial(self):
        """Muestra todas las operaciones almacenadas en el historial"""
        if not self._historial:
            print("No hay operaciones en el historial.")
            return
        
        print("\n--- Historial de Operaciones ---")
        contador = 1
        for operacion in self._historial:
            print(f"{contador}. {operacion['operacion']} = {operacion['resultado']}")
            contador += 1


"""--- FUNCIÓN INTERPRETADORA DE EXPRESIONES ---"""
def interpretar_expresion(expresion):
    """
    Interpreta expresiones matemáticas y extrae números y operador
    Ejemplo: "5 + 3" → (5.0, 3.0, '+')
    """
    # Buscar operadores en la expresión
    for operador in ['+', '-', '*', '/']:
        if operador in expresion:
            # Dividir la expresión usando el operador como separador
            partes = expresion.split(operador)
            if len(partes) == 2:
                try:
                    # Convertir a números flotantes eliminando espacios
                    num1 = float(partes[0].strip())
                    num2 = float(partes[1].strip())
                    return num1, num2, operador
                except ValueError:
                    # Si la conversión falla, continuar con siguiente operador
                    return None
    return None


"""--- PROGRAMA PRINCIPAL (MAIN) ---"""
def main():
    """
    Función principal que ejecuta el bucle de la calculadora
    """
    # Crear instancia de la calculadora
    calc = Calculadora()
    
    # Mostrar instrucciones iniciales
    print("Calculadora Básica. Escribe 'salir' para terminar o 'historial' para ver operaciones.\n")
    
    # Bucle principal
    while True:
        # Capturar entrada del usuario
        entrada = input("Ingresa la operación (ejemplo: 5 + 5): ")
        
        # Comando para salir
        if entrada.strip().lower() == "salir":
            print("¡Hasta pronto!")
            break
        
        # Comando para ver historial
        if entrada.strip().lower() == "historial":
            calc.ver_historial()
            continue
        
        # Interpretar la expresión matemática
        resultado = interpretar_expresion(entrada)
        if not resultado:
            print("Expresión no válida. Usa el formato: número operador número (ej. 5 + 5)\n")
            continue
        
        # Extraer números y operador
        num1, num2, operador = resultado
        
        try:
            # Asignar números usando setters
            calc.numero1 = num1
            calc.numero2 = num2
            
            # Ejecutar la operación correspondiente
            if operador == '+':
                print("Resultado:", calc.sumar())
            elif operador == '-':
                print("Resultado:", calc.restar())
            elif operador == '*':
                print("Resultado:", calc.multiplicar())
            elif operador == '/':
                print("Resultado:", calc.dividir())
                
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"Error inesperado: {e}")


# Punto de entrada del programa
if __name__ == "__main__":
    main()